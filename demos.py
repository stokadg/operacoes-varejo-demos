"""Demonstrações locais; não acessam ERP, Sheets nem serviços externos."""
from collections import Counter
from copy import deepcopy
from dataclasses import dataclass
import json


def catalog_plan(source, target):
    """Planeja apenas quando SKU e GTIN identificam um item único nos dois lados."""
    def counts(rows, key):
        return Counter(row[key] for row in rows if row.get(key))

    indexes = [counts(rows, key) for rows in (source, target) for key in ("sku", "gtin")]
    by_sku = {row["sku"]: row for row in source}
    plan, review = [], []
    for row in target:
        sku, gtin = row["sku"], row.get("gtin")
        reference = by_sku.get(sku)
        if not gtin or not reference or reference.get("gtin") != gtin or any(
            index[key] != 1 for index, key in zip(indexes, (sku, gtin, sku, gtin))
        ):
            review.append(sku)
        elif row["cost_cents"] != reference["cost_cents"]:
            plan.append((sku, gtin, row["cost_cents"], reference["cost_cents"]))
    return tuple(plan), review


def apply_costs(source, target, approved):
    current, _ = catalog_plan(source, target)
    if approved != current:
        raise ValueError("Plano desatualizado")
    result = deepcopy(target)
    by_sku = {row["sku"]: row for row in result}
    for sku, _, _, new in approved:
        by_sku[sku]["cost_cents"] = new
    return result


@dataclass(frozen=True)
class Roster:
    period: str
    before: tuple
    after: tuple


def roster_preview(period, current, proposed, locked, eligible, prior):
    if len(proposed) != 7 or not set(proposed) <= set(eligible):
        raise ValueError("Semana inválida ou pessoa não habilitada")
    if any(proposed[day] != person for day, person in locked.items()):
        raise ValueError("Dia travado")
    repeats = [day + 1 for day, person in enumerate(proposed) if prior[day] == person]
    return Roster(period, current, proposed), repeats


def roster_apply(plan, destination, confirm=False):
    if destination.get(plan.period, ()) != plan.before:
        raise ValueError("Destino mudou desde a prévia")
    if plan.before and plan.before != plan.after and not confirm:
        raise ValueError("Confirme sobrescrita")
    return {**destination, plan.period: plan.after}


def roster_undo(plan, destination):
    if destination.get(plan.period) != plan.after:
        raise ValueError("Desfazer apagaria alteração posterior")
    restored = dict(destination)
    if plan.before:
        restored[plan.period] = plan.before
    else:
        del restored[plan.period]
    return restored


class FakeAPI:
    def __init__(self, commits):
        self.value = 10
        self.writes = 0
        self.commits = commits

    def write(self, intended):
        self.writes += 1
        if self.commits:
            self.value = intended
        raise TimeoutError("Confirmação perdida")

    def read(self):
        return self.value


def send_once(api, journal, intended):
    if journal.get("status") in {"pending", "manual_review"}:
        raise ValueError("Nova escrita bloqueada")
    journal.update(status="pending", before=api.read(), intended=intended)
    try:
        api.write(intended)
    except TimeoutError:
        return "pending"


def reconcile(api, journal):
    if journal.get("status") != "pending":
        raise ValueError("Não há escrita pendente")
    observed = api.read()
    status = "target_observed" if observed == journal["intended"] != journal["before"] else "manual_review"
    journal.update(status=status, observed=observed)
    return status


def catalog_fixture():
    source = [
        dict(sku="DEMO-01", gtin="FICT-01", cost_cents=1200),
        dict(sku="DEMO-02", gtin="FICT-02", cost_cents=1500),
    ]
    target = [
        dict(sku="DEMO-01", gtin="FICT-01", cost_cents=1000, price_cents=2500),
        dict(sku="DEMO-02", gtin="FICT-X", cost_cents=1400, price_cents=3000),
    ]
    return source, target


def roster_fixture():
    before = ("Pessoa A",) * 7
    proposed = ("Pessoa A",) + ("Pessoa B",) * 6
    return roster_preview("Semana 2", before, proposed, {0: "Pessoa A"},
                          {"Pessoa A", "Pessoa B"}, before)


def demo():
    source, target = catalog_fixture()
    plan, review = catalog_plan(source, target)
    after = apply_costs(source, target, plan)
    week, repeats = roster_fixture()
    calendar = {week.period: week.before}
    applied = roster_apply(week, calendar, confirm=True)
    api, journal = FakeAPI(commits=True), {}
    send_once(api, journal, 20)
    reconcile(api, journal)
    return {
        "synthetic": True,
        "catalog": {"before": target, "plan": plan, "review": review, "after": after},
        "roster": {"before": calendar, "preview": week.after,
                   "repeated_days": repeats, "applied": applied,
                   "undo": roster_undo(week, applied)},
        "uncertain_write": {**journal, "write_calls": api.writes},
    }


if __name__ == "__main__":
    print(json.dumps(demo(), indent=2, ensure_ascii=False))

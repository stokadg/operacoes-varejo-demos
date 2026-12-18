from copy import deepcopy
import unittest
from demos import (FakeAPI, apply_costs, catalog_fixture, catalog_plan, reconcile,
                   roster_apply, roster_fixture, roster_preview, roster_undo,
                   send_once)


class Catalog(unittest.TestCase):
    def test_changes_only_approved_cost_and_preserves_input(self):
        source, target = catalog_fixture()
        before = deepcopy(target)
        plan, review = catalog_plan(source, target)
        self.assertEqual(review, ["DEMO-02"])
        expected = deepcopy(before)
        expected[0]["cost_cents"] = 1200
        self.assertEqual(apply_costs(source, target, plan), expected)
        self.assertEqual(target, before)

    def test_rejects_duplicate_gtin(self):
        source, target = catalog_fixture()
        source.append(dict(source[0], sku="DEMO-03"))
        self.assertEqual(catalog_plan(source, target)[0], ())

    def test_rejects_stale_plan(self):
        source, target = catalog_fixture()
        plan, _ = catalog_plan(source, target)
        target[0]["cost_cents"] += 1
        with self.assertRaisesRegex(ValueError, "desatualizado"):
            apply_costs(source, target, plan)


class Roster(unittest.TestCase):
    def test_flags_rotation_and_requires_confirmation(self):
        plan, repeats = roster_fixture()
        self.assertEqual(repeats, [1])
        with self.assertRaisesRegex(ValueError, "sobrescrita"):
            roster_apply(plan, {plan.period: plan.before})

    def test_undo_restores_exactly_and_preserves_other_period(self):
        plan, _ = roster_fixture()
        original = {plan.period: plan.before, "Semana 1": ("Pessoa B",) * 7}
        applied = roster_apply(plan, original, confirm=True)
        self.assertEqual(applied[plan.period], plan.after)
        self.assertEqual(roster_undo(plan, applied), original)

    def test_undo_refuses_to_erase_later_change(self):
        plan, _ = roster_fixture()
        with self.assertRaisesRegex(ValueError, "posterior"):
            roster_undo(plan, {plan.period: plan.before})

    def test_locked_day_cannot_change(self):
        plan, _ = roster_fixture()
        with self.assertRaisesRegex(ValueError, "travado"):
            roster_preview(plan.period, plan.before, plan.after, {0: "Pessoa B"},
                           {"Pessoa A", "Pessoa B"}, plan.before)


class UncertainWrite(unittest.TestCase):
    def test_recovery_reads_without_resending(self):
        api, journal = FakeAPI(commits=True), {}
        self.assertEqual(send_once(api, journal, 20), "pending")
        with self.assertRaisesRegex(ValueError, "bloqueada"):
            send_once(api, journal, 20)
        self.assertEqual(reconcile(api, journal), "target_observed")
        self.assertEqual(api.writes, 1)

    def test_no_effect_requires_manual_review(self):
        api, journal = FakeAPI(commits=False), {}
        send_once(api, journal, 20)
        self.assertEqual(reconcile(api, journal), "manual_review")
        with self.assertRaises(ValueError):
            send_once(api, journal, 20)
        self.assertEqual(api.writes, 1)


if __name__ == "__main__":
    unittest.main()

# Portfólio técnico — automação de operações no varejo

Três demonstrações independentes, feitas para portfólio com assistência de IA, a partir de problemas de operação multiloja. Todos os dados são fictícios. Não há código de produção, acesso a serviços ou dependências externas.

## Rode em menos de um minuto

Requer Python 3.10 ou posterior. Na raiz:

```sh
python3 -m unittest -v
python3 demos.py
```

O primeiro comando testa os contratos. O segundo imprime a evidência antes/depois em JSON. O workflow **Tests** executa ambos em push e pull request; consulte a aba Actions para verificar o resultado de cada execução.

## O que olhar no JSON

- **Catálogo:** DEMO-01 tem apenas o custo alterado de 1000 para 1200 centavos. DEMO-02 não é alterado e vai para revisão por divergência de identidade. O teste também cobre duplicidade e plano desatualizado.
- **Escalas:** a prévia sinaliza repetição no primeiro dia, que está travado. A escrita exige confirmação se houver sobrescrita. O desfazer restaura a semana anterior, mas se recusa a apagar uma edição posterior.
- **Escrita incerta:** o serviço fictício aplica uma mudança e perde a confirmação. A leitura observa o estado desejado e o contador registra uma única chamada de escrita. Quando o valor não muda, o teste exige revisão manual.

Leia [os estudos de caso](PORTFOLIO.md) para conhecer meu papel, os limites de cada demonstração e a evidência que sustenta cada afirmação.

## English summary

AI-assisted portfolio of business process automation with synthetic data: catalog reconciliation, controlled publishing with rollback, and uncertain API write recovery. These standalone demos do not integrate with production systems. See [case studies](PORTFOLIO.md) for context, contributions and limitations.

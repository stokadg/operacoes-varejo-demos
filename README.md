# Retail Operations & AI Automation — Gustavo Gomes

Portfólio de automação de processos empresariais, governança de dados e integração de sistemas, com desenvolvimento assistido por IA.

**English:** This portfolio presents case studies on translating business rules into testable automation contracts: scope, approval, exception handling and verification. The planned demos use synthetic data and are not copies of production systems.

## Estudos de caso

### 1. Reconciliação de catálogo em uma operação multiloja

**Problema:** o mesmo SKU pode identificar produtos distintos. Um relatório de divergências não constitui autorização de escrita.

**Meu papel:** definição de escopo por loja e campo, revisão de exceções e aprovação de alterações pontuais. A implementação e conferência por releitura foram colaborativas, com agentes de IA.

**Desenho:** incluir no plano somente itens com SKU e GTIN coincidentes e únicos em ambos os catálogos; encaminhar duplicidades à revisão; recalcular o plano antes de aplicar e exigir nova aprovação se os dados mudaram.

**Cenário de demonstração:** alterar somente um custo, preservar o preço e não alterar o cadastro ambíguo. Identificadores fictícios; não valida checksum de GTIN nem integra um ERP real.

### 2. Publicação de escalas com prévia e desfazer

**Problema:** calcular e publicar são operações distintas; uma edição manual legítima pode ser sobrescrita.

**Meu papel:** definir regras, travas e sobrescrita; integrar menu e serviço avançado no Apps Script e validar versões instaladas. Implementação colaborativa; não equivale a implantação em todas as lojas.

**Desenho:** separar proposta, prévia e confirmação; bloquear publicação se o destino mudou; exigir confirmação para sobrescrita; permitir desfazer somente enquanto o destino corresponder ao estado publicado.

**Cenário de demonstração:** restaurar o período original e preservar outra semana; recusar desfazer quando houve edição posterior. Não reproduz a integração com Sheets ou o rodízio completo.

### 3. Recuperação de escrita sem confirmação

**Problema:** timeout pode significar que a escrita não ocorreu ou que ocorreu e só a resposta se perdeu. Reenviar sem verificar pode duplicar efeitos.

**Meu papel:** definir comportamento esperado e conduzir a validação de um piloto simulado, implementado e executado em colaboração com agentes.

**Desenho:** registrar intenção antes da escrita, bloquear novas escritas enquanto houver incerteza, reconciliar por leitura e encaminhar para revisão quando as evidências forem insuficientes.

**Cenário de demonstração:** simular os casos de escrita efetuada e não efetuada após perda de resposta, sem reenvio automático. O registro em memória não comprova persistência, concorrência ou recuperação após reinício.

## Escopo e verificabilidade

- Todos os exemplos demonstrativos utilizam dados fictícios.
- Os estudos descrevem o método e contribuições pessoais, não ganhos de produção verificados ou autoria individual de código desenvolvido com IA.
- Código e testes serão incorporados após a revisão do pacote demonstrativo. Resultados de CI serão divulgados somente após execução verificável.

## Outro projeto público

- [NFe DestSync](https://github.com/stokadg/NFe-DestSync) — ferramenta Windows para processamento de XML de NF-e no fluxo de ERP.

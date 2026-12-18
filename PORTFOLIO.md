# Gustavo — estudos de caso para GitHub e LinkedIn

**Posicionamento:** Operações Financeiras · ERP e Qualidade de Dados · Automação de Processos com IA

Meu trabalho é transformar regras da operação em critérios que possam ser testados: o que muda, o que precisa permanecer intacto, como tratar exceções e como verificar o resultado. Os casos abaixo foram reconstruídos com código novo e dados fictícios. Eles demonstram o método, não reproduzem o ambiente da empresa nem atestam ganhos de produção.

## 1. Reconciliação de catálogo em uma operação multiloja

**Problema.** Dois cadastros com o mesmo SKU podem não representar o mesmo item. Copiar um custo sem conferir a identidade pode alinhar o número no lugar errado. Além disso, um levantamento de divergências não é uma autorização para corrigi-las.

**Meu papel.** Defini o escopo por loja e campo, revisei exceções e aprovei alterações pontuais. A implementação e a conferência por releitura foram feitas em colaboração com agentes. Não reivindico autoria individual do executor.

**Decisão técnica.** Na demo, o plano só inclui itens com SKU e GTIN coincidentes e únicos nos dois lados. Divergência ou duplicidade vai para revisão. Antes de aplicar, o programa recalcula o plano: se os dados relevantes mudaram, exige uma nova aprovação em vez de reaproveitar o plano anterior. Na execução real, piloto e releitura são etapas distintas da aprovação.

**Resultado demonstrável.** Um custo muda e o preço fica intacto; o cadastro ambíguo não é alterado. Os testes cobrem os três pontos: alteração restrita, duplicidade e plano vencido. A demo usa identificadores fictícios no lugar de GTINs válidos; não valida checksum nem integra ERP.

## 2. Publicação de escalas com prévia e desfazer

**Problema.** Calcular uma escala e publicá-la são operações diferentes. Uma semana correta no planejamento ainda pode sobrescrever uma edição manual legítima no destino.

**Meu papel.** Defini regras de folga, rodízio, travas e sobrescrita. Integrei o menu e o serviço avançado no Apps Script e validei versões instaladas. A implementação do fluxo foi colaborativa; minha validação não deve ser apresentada como implantação completa em todas as lojas.

**Decisão técnica.** A publicação recebe uma proposta, confere o período e as travas, sinaliza repetição e registra o estado anterior. Se o destino mudou desde a prévia, a aplicação para. Se o período já está preenchido, a sobrescrita exige confirmação. Desfazer só é permitido enquanto o destino ainda corresponde ao que foi publicado.

**Resultado demonstrável.** O teste restaura o período original, preserva outra semana e impede que o desfazer apague uma alteração posterior. A demo em Python mostra o contrato da publicação, não o sorteio, a integração com Sheets nem o rodízio mensal completo.

## 3. Recuperação de escrita sem confirmação

**Problema.** Um timeout pode significar que a alteração não ocorreu ou que ocorreu e só a resposta se perdeu. Repetir sem conferir pode duplicar o efeito.

**Meu papel.** Pedi e acompanhei o piloto de recuperação, defini o comportamento esperado e aceitei o teste com ressalvas. Os agentes implementaram e executaram o simulador compartilhado. A pendência era encontrada via registro; não foi demonstrada descoberta autônoma de uma operação desconhecida.

**Decisão técnica.** Registrar a intenção antes da escrita, bloquear novas escritas enquanto houver incerteza e consultar o estado antes de decidir. Observar o valor pretendido não identifica quem o gravou. Se não houver evidência suficiente para resolver a pendência, encaminhar para revisão em vez de reenviar automaticamente.

**Resultado demonstrável.** Dois testes cobrem “gravou e a resposta se perdeu” e “não gravou e a resposta se perdeu”. O contador permanece em uma tentativa em ambos. A demo usa um registro em memória: não comprova persistência, concorrência ou recuperação após reiniciar um processo.

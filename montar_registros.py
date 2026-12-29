from pathlib import Path
import html
import shutil

ROOT=Path(__file__).parent
SOURCE=ROOT.parent/'dio-agent'
def save(name,text):
    p=ROOT/name;p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(text.strip()+'\n',encoding='utf-8')

records={
'01-configurar':('Configure — DIO Agent no Codex', '''# Pedido aplicado
Oi! Quem é você e como pode me ajudar nos meus estudos na DIO?

# Resposta produzida nesta sessão
Sou o DIO Agent nesta execução do Codex, seguindo as instruções do repositório oficial. Posso explicar conceitos, orientar desafios com dicas e organizar seus estudos a partir da trilha e do tempo disponível.

# Configuração conferida
O repositório oficial foi clonado para uma pasta local chamada dio-agent. Foram lidos AGENTS.md, agent/persona.md e as skills explain-concept, unblock-challenge e study-plan. O harness utilizado foi o Codex já disponível; não houve instalação do Antigravity nem troca de modelo.

Adaptação: a conversa continuou na sessão existente do Codex, com leitura explícita das instruções e uso da pasta do agente para consultar seus arquivos. Não foi criada uma nova conversa nem afirmada detecção automática do AGENTS.md nesta sessão. A cópia dos arquivos em configuracao/ permite abrir o agente em uma sessão futura.
'''),
'02-estudar':('Estudar — o que é uma skill', '''# Pedido aplicado a partir do README
Me explica o que é uma skill de um agente de IA. Use uma explicação introdutória.

# Skill utilizada
explain-concept: definição simples, analogia, exemplo e confusão comum.

# Resposta produzida nesta sessão
Uma skill é um guia de instruções para uma tarefa específica. Pense numa receita: ela orienta os passos, mas quem executa precisa observar o contexto.

No DIO Agent, a skill explain-concept orienta a descobrir seu nível, explicar de forma simples e verificar o entendimento. Ela não é um modelo de IA separado. O harness é o ambiente onde o agente trabalha; a skill orienta como ele aborda uma tarefa.

Exemplo concreto: ao receber uma dúvida de conceito, o agente lê skills/explain-concept/SKILL.md e segue o processo. Para organizar os estudos, usa study-plan, com outro conjunto de instruções.

# Checagem proposta
Se o agente precisa montar um cronograma, qual é o papel da skill e qual é o papel do harness? Essa é uma pergunta de revisão sugerida; não há resposta do estudante registrada.
'''),
'03-praticar':('Praticar — atribuir não é acumular', '''# Exemplo de prática
Foi usado o exercício de soma de 1 até N do próprio template, não um erro atribuído ao usuário.

O exemplo inicial contém:
let soma = 0;
for (let i = 1; i <= n; i++) {
  soma = i;
}

# Skill utilizada
unblock-challenge, nos primeiros degraus: conceito e direção. A solução completa não foi fornecida.

# Dica produzida nesta sessão
Para N = 3, acompanhe o valor de soma: ele vira 1, depois 2, depois 3. A atribuição substitui o valor anterior em vez de acumular.

O que o problema precisa guardar é um total parcial. Antes de alterar o código, compare o valor anterior de soma com o número atual e pense em como os dois deveriam participar do próximo total.

# Próximo passo do estudante
Fazer a simulação manual, ajustar a atualização do acumulador e testar N = 1 e N = 3. Depois explicar com as próprias palavras o que mudou.

# Limite do registro
A dica foi executada e registrada. O usuário não confirmou que resolveu o exercício; esta entrega não declara um desbloqueio ou aprendizado comprovado que não ocorreu na conversa.
'''),
'04-planejar':('Planejar — CI&T · Jornada GenAI', '''# Contexto fornecido pelo usuário
Trilha: CI&T - Jornada GenAI.
Link: https://web.dio.me/track/ci-t-jornada-genai
Tempo disponível confirmado: 3 horas por semana.
Os cinco títulos abaixo foram fornecidos pelo usuário na conversa, na ordem apresentada na trilha.

# Skill utilizada
study-plan, com módulos reais informados pelo estudante. A consulta pelo navegador ficou indisponível; não houve raspagem nem invenção de ementa.

# Plano proposto — estimativa inicial
Objetivo: avançar de forma consistente na trilha e registrar evidências de estudo, prática e portfólio.
Nível usado para a proposta: abordagem introdutória, a confirmar. Não foi atribuído ao usuário um nível que ele não informou.
Prazo: não foi informado um prazo obrigatório. Proposta revisável de 10 semanas, 30 horas disponíveis; não é a carga horária oficial nem uma garantia de conclusão do Bootcamp.

Semanas 1–2 · Potencializando Sua Jornada com Inteligência Artificial e Agentes
6 horas reservadas. Estudar agente, harness e skill; revisar a configuração e documentar um exemplo. Marco: explicar a diferença entre os três conceitos e localizar uma skill no repositório.

Semanas 3–4 · Prompt e Contexto: Do Objetivo ao Plano com IA
6 horas reservadas. Praticar contexto, objetivo, limites e critérios de sucesso. Marco: comparar um pedido inicial e um pedido revisado, mostrando o que ficou mais verificável.

Semanas 5–6 · Do Plano à Ação com um Assistente de IA
6 horas reservadas. Delegar uma tarefa pequena, conferir o plano e validar a saída. Marco: registrar uma execução com checkpoints e distinguir revisão da IA de aprovação humana.

Semanas 7–8 · Desenvolvendo Software com Agentes de IA: Da Spec ao Code Review
6 horas reservadas. Ler as atividades do módulo e praticar especificação, implementação pequena, testes e revisão. Marco: uma alteração verificável com explicação do teste e da revisão. As atividades propostas aqui são sugestões de prática, não uma ementa oficial detalhada.

Semanas 9–10 · Preparando Sua Candidatura ao CI&T Next Gen AI
6 horas reservadas. Seguir as orientações reais do módulo, revisar README e exemplos do portfólio, relacionando cada afirmação a uma evidência. Marco: checklist de candidatura revisado. Não enviar candidatura automaticamente nem prometer seleção.

# Rotina semanal sugerida
Três blocos flexíveis de 60 minutos, sem impor dias não informados:
1. Estudar as próximas atividades do módulo e anotar dúvidas.
2. Praticar um conceito ou atividade e guardar a evidência.
3. Revisar, registrar o progresso e preparar o próximo bloco.
Total: 3 horas por semana. Se uma sessão for perdida, replanejar; não somar tempo indisponível.

# Acompanhamento e ajuste
Ao fim da semana 2, comparar atividades concluídas com o planejado. Se o conteúdo não couber, ampliar as semanas ou reduzir práticas complementares, preservando as atividades obrigatórias. Não avançar só para cumprir o calendário.

Quando a carga horária restante estiver disponível, dividir as horas pelo ritmo de 3 h/semana e reservar tempo adicional para prática. O plano atual distribui capacidade, não estima duração oficial de cada módulo.

Sugestão da skill: registrar dias e tempo na Meta de Estudo da DIO, caso o recurso esteja disponível na trilha. Nenhuma configuração foi alterada pelo assistente.

# Decisão pendente
Confirmar se os blocos de 60 minutos e o ritmo de duas semanas por módulo fazem sentido. O usuário confirmou a disponibilidade, mas ainda não aprovou esta distribuição.
''')}

style='''body{margin:0;background:#edf2f8;color:#14243b;font:18px/1.6 Segoe UI,sans-serif}main{max-width:1120px;margin:35px auto;padding:40px;background:white;border-top:8px solid #157d88}h1{font-size:30px;margin:0 0 18px}h2{font-size:21px;color:#137580;margin-top:26px}p{white-space:pre-wrap}aside{background:#eaf1fa;padding:14px;font-size:15px;color:#43566e}small{color:#587088}'''
for slug,(title,body) in records.items():
    save(f'registros/{slug}.md', '# '+title+'\n\n'+body)
    sections=[]
    for block in body.strip().split('\n\n'):
        if block.startswith('# '):
            lines=block.split('\n',1)
            sections.append('<h2>'+html.escape(lines[0][2:])+'</h2>'+('<p>'+html.escape(lines[1])+'</p>' if len(lines)>1 else ''))
        else:
            sections.append('<p>'+html.escape(block)+'</p>')
    save(f'evidencias/{slug}.html','<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>'+title+'</title><style>'+style+'</style><main><small>DIO AGENT NA PRÁTICA · REGISTRO DA EXECUÇÃO</small><h1>'+title+'</h1><aside>Documento da execução pelo Codex. A captura mostra este registro no navegador; não é uma reprodução visual da interface do chat.</aside>'+''.join(sections)+'</main></html>')

# Uma cópia portátil da configuração, sem o histórico Git da origem.
for name in ['AGENTS.md','CLAUDE.md','agent','skills','docs']:
    source=SOURCE/name;target=ROOT/'configuracao'/name
    if source.is_dir():
        shutil.copytree(source,target,dirs_exist_ok=True)
    else:
        target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(source,target)
save('configuracao/ORIGEM.md', '''# Origem dos arquivos
Cópia de https://github.com/digitalinnovationone/dio-agent, commit 5f5e11d95583d0eabcd883b214ef0e51bfb8889c.
AGENTS.md, CLAUDE.md, agent/, skills/ e docs/ preservados sem alterações.
Abra esta pasta configuracao em uma nova sessão do harness para usar a configuração portátil. Nesta entrega as instruções foram lidas explicitamente na sessão já existente do Codex.
''')
original=(ROOT/'README.md').read_text(encoding='utf-8').split('## Minha entrega')[0]
delivery='''## Minha entrega

### Configure
Usei o Codex já disponível como harness e baixei o DIO Agent oficial com Git. Li explicitamente o AGENTS.md, a persona e as três skills utilizadas nesta sessão existente. O agente se apresentou e explicou seu papel de mentor. Não houve instalação do Antigravity nem troca de modelo.

A [configuração portátil](configuracao/AGENTS.md) foi incluída para abrir em uma nova sessão. O [registro de configuração](registros/01-configurar.md) explica a adaptação, sem alegar que uma nova conversa detectou automaticamente os arquivos.

![Registro da apresentação do DIO Agent](evidencias/01-configurar.png)

### Estudar
Usei a skill explain-concept para explicar o que é uma skill, com a analogia de receita e a distinção entre guia de instruções, modelo e harness. A pergunta de revisão está registrada; não há confirmação de entendimento presumida.

[Pedido e explicação](registros/02-estudar.md).

![Registro da explicação de skill](evidencias/02-estudar.png)

### Praticar
Usei a skill unblock-challenge com o exemplo de soma de 1 até N do template. A dica foi acompanhar o valor do acumulador e perceber que a atribuição substituía o total anterior. Não foi entregue código completo nem afirmado que o estudante resolveu o exercício.

[Exemplo, dica e próximos testes](registros/03-praticar.md).

![Registro da dica gradual](evidencias/03-praticar.png)

### Planejar
O usuário informou a trilha **CI&T - Jornada GenAI**, os cinco módulos e **3 horas por semana**. A skill study-plan produziu uma proposta de 10 semanas na ordem desses módulos, com marcos e revisão do ritmo. As 30 horas são capacidade reservada estimada, não a duração oficial do Bootcamp. A distribuição ainda depende da avaliação do estudante.

[Plano completo e critérios de ajuste](registros/04-planejar.md).

![Registro do plano de estudos](evidencias/04-planejar.png)

### Como foi para você
Nesta execução assistida, as skills ajudaram a separar três necessidades: entender um conceito, receber uma dica gradual e transformar os módulos reais da trilha em um plano. A adaptação foi usar a sessão existente do Codex e ler as instruções explicitamente. O usuário forneceu a trilha, os módulos e a disponibilidade; não foi fabricado um depoimento pessoal nem uma confirmação de aprendizado. A avaliação pessoal e a prática do exercício continuam com o estudante.

### Evidências e reprodução
Os quatro prints são capturas reais dos registros desta execução abertos no navegador. **Não são prints da interface do Codex.** Os arquivos em registros/ preservam o conteúdo textual e as limitações. Essa forma de documentação usa a alternativa de descrição em texto permitida no enunciado.

Para reproduzir: abra configuracao/ no Codex, use os prompts do template e compare a abordagem com os registros. No planejamento, confirme nível, prazo, atividades restantes e disponibilidade antes de aceitar o cronograma. Não há credenciais nem dados privados nos registros.

Fontes: [template oficial](https://github.com/digitalinnovationone/dio-agent-na-pratica), commit b49a41d8356796ca2cbeee9035fcf4adb7ee8d2b; [DIO Agent oficial](https://github.com/digitalinnovationone/dio-agent), commit 5f5e11d95583d0eabcd883b214ef0e51bfb8889c. Autoria das instruções originais preservada.
'''
save('README.md',original+delivery)
save('DESCRICAO-ENTREGA.md','''# Descrição para entrega
Configurei o DIO Agent no Codex a partir das instruções do repositório oficial e documentei quatro etapas: apresentação do agente, explicação do conceito de skill, orientação gradual para o exercício de soma de 1 até N e planejamento da trilha CI&T - Jornada GenAI. O plano segue os cinco módulos informados e considera 3 horas de estudo por semana, com marcos e ajustes de ritmo. O repositório inclui a configuração portátil, registros textuais e capturas desses registros, com transparência sobre as adaptações e sem afirmar aprendizado ou conclusão ainda não confirmados.
''')
print('Quatro registros e configuração portátil preparados.')

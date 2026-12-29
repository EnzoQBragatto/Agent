# DIO Agent na Prática

Desafio de Projeto da [DIO](https://dio.me): configure o [DIO Agent](https://github.com/digitalinnovationone/dio-agent) e use as skills dele para estudar, praticar e planejar a sua carreira.

## Como fazer

1. Clique em **Use this template** para criar a sua cópia deste repositório.
2. Siga os passos abaixo, copiando cada prompt para o DIO Agent.
3. Preencha a seção [Minha entrega](#minha-entrega) e entregue o link da sua cópia na DIO.

## 1. Configure o DIO Agent

- Instale um harness. Recomendamos o [Google Antigravity](https://antigravity.google/docs), mas qualquer um [da lista do DIO Agent](https://github.com/digitalinnovationone/dio-agent#-comece-em-3-passos) funciona.
- Baixe o [DIO Agent](https://github.com/digitalinnovationone/dio-agent) em **Code**, **Download ZIP**, e extraia.
- No harness, abra a pasta que tem o arquivo `AGENTS.md` e mande:

```
Oi!
Quem é você e como pode me ajudar nos meus estudos na DIO?
```

Se ele se apresentar como DIO Agent, está tudo certo.

## 2. Estudar

Troque o conceito pelo que você quer entender:

```
Me explica o que é uma skill de um agente de IA.
Meu nível: uso IA no dia a dia, mas nunca configurei um agente.
```

## 3. Praticar

Use um desafio em que você travou ou este exemplo:

```
Estou travado em um Desafio de Código da DIO.
O desafio pede a soma de todos os números de 1 até N.
Meu código imprime só o último número, não a soma:
let n = parseInt(gets());
let soma = 0;
for (let i = 1; i <= n; i++) {
  soma = i;
}
print(soma);
Me ajuda a destravar sem dar a resposta pronta.
```

## 4. Planejar

Preencha os colchetes com a sua Trilha:

```
Quero montar um plano de estudos.
Trilha: [link do seu Bootcamp ou Formação]
Objetivo: concluir em [4 semanas].
Meu nível: [iniciante, intermediário ou avançado].
Tempo: [1 hora por dia, de segunda a sexta].
```

## Bônus: seu próximo passo

Se você quer construir com IA:

```
Quero escolher meu próximo passo na Carreira AI Builder.
Quero construir: [um app para os pedidos do meu negócio].
Programação: [nenhuma, o básico ou trabalho com isso].
Objetivo: [tirar uma ideia do papel].
```

---

## Minha entrega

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

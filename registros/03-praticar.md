# Praticar — atribuir não é acumular

# Exemplo de prática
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

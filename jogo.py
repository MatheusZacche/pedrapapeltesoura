## Jogo > Pedra, Papel, Tesoura
#
# Roadmap do exercício:
#
# 1. Capturar a escolha do usuário
#    - Aplicar .lower() para padronizar a entrada
#    - Validar se a resposta é uma das opções válidas (pedra, papel ou tesoura)
#    - Se inválida, informar o erro e pedir novamente
#
# 2. Gerar a escolha do computador
#    - Usar random.choice() para sortear entre as 3 opções
#
# 3. Comparar as escolhas e definir o resultado
#    - Pedra ganha de Tesoura
#    - Tesoura ganha de Papel
#    - Papel ganha de Pedra
#    - Mesma escolha = Empate
#
# 4. Exibir o resultado (vitória, derrota ou empate)
#
# 5. Perguntar se o usuário quer jogar novamente
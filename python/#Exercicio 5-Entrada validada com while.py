# Exercício 5 – Entrada validada com while

# 1. Definir uma senha fixa
senha_correta = "102030"

# 2. Criar um while
senha = ""

while senha != senha_correta:

    # 3. Pedir ao usuário para digitar a senha
    senha = input("Digite a senha: ")

    # 4. Se estiver incorreta, avisar
    if senha != senha_correta:
        print("Senha incorreta, tente novamente.")

# 5. Se estiver correta, mostrar mensagem
print("Seu acesso está liberado!")

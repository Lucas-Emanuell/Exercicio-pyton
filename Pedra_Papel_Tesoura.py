
import random

opcoes = ["pedra", "papel", "tesoura"]

computador = random.choice(opcoes)

jogador = input("Escolha pedra, papel ou tesoura: ").lower()

print("O computador escolheu:", computador)

if jogador not in opcoes:
    print("Opção inválida!")

elif jogador == computador:
    print("Empate!")

elif jogador == "pedra" and computador == "tesoura":
    print("Você venceu!")

elif jogador == "papel" and computador == "pedra":
    print("Você venceu!")

elif jogador == "tesoura" and computador == "papel":
    print("Você venceu!")

else:
    print("Você perdeu!")

import os
import random

def menu():
    while True:
        os.system('clear')
        print('*********')
        print('JO-KEN-PO')
        print('*********')
        print("1 - papel\n2 - Tesoura\n3 - Pedra\n")
        mao = int(input('Escolha uma opcao acima: '))
        if 1 <= mao <= 3:
            break
        else:
            print('Opcao invalida!')
    return mao


def jokenpo(mao):
    ad = ["papel", "tesoura", "pedra"]
    ad2 = random.choice(ad)
    mao2 = ""
    #1 - papel 2 - Tesoura 3 - Pedra
    if mao == 1:
        mao2 = "papel"
    if mao == 2:
        mao2 = "tesoura"
    if mao == 3:
        mao2 = "pedra"

    if mao2 == ad2:
        print("empate")
    elif mao2 == "papel" and  ad2 == "pedra":
        print(f"P1 = {mao2}\nPC = {ad2}\nvoce ganhou")
    elif mao2 == "pedra" and ad2 == "tesoura":
        print(f"P1 = {mao2}\nPC = {ad2}\nvoce ganhou")
    elif mao2 == "tesoura" and ad2 == "papel":
        print(f"P1 = {mao2}\nPC = {ad2}\nvoce ganhou")
    else:
        print(f"P1 = {mao2}\nPC = {ad2}\nvoce perdeu")



















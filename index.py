# Menu do Jogo
from time import sleep
from cores import colorir


opcoes = ["Jogar", "Opções", "Sair"]
opcao_jogador=0
"""
print(colorir.branco)
sleep(0.5)
print("_____________________________________________")
sleep(0.5)
print(colorir.azul)
print("(1) Jogar")
sleep(0.5)
print("(2) Opções")
sleep(0.5)
print("(3) Sair")
sleep(0.5)
print(colorir.branco)
print("_____________________________________________")
opcao_menu = input('Opção: ')
"""

def menu_inicial():
    contador_menu = 0
    print(colorir.branco)
    print("_____________________________________________")
    for opcao in opcoes:
        print(colorir.azul)
        sleep(0.5)
        print(f"({contador_menu + 1}) - {opcao}")
        contador_menu += 1
    print(colorir.branco)
    print("_____________________________________________")   
    opcao_menu = input('Opção: ') 

    return opcao_menu

# Loop do Menu
while opcao_jogador == 0:
    opcao_jogador=menu_inicial()
    print(f"\nOpção selecionada {opcao_jogador}")

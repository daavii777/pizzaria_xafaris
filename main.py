
from opcao import pedir_pizza, cardapio, contato
from colorama import init, Fore, Style

# Inicializa o colorama
# Para escolher a cor do texto, use Fore.RED, Fore.GREEN, etc.
# Para escolher o estilo do texto, use Style.BRIGHT, Style.DIM, etc.
init(autoreset=True)

def main():
    print("_________________________________________")
    print(f"{Fore.RED}{Style.BRIGHT}BEM-VINDO Á PIZZARIA XAFARIS")
    print()
    print("1 - Peça a sua pizza")
    print("2 - Cardápio")
    print("3 - Contatos")
    print("0 - Sair")
    print("_________________________________________")

    while True:
        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print(f"{Fore.MAGENTA}{Style.BRIGHT}Entrada inválida/digite um número.")
            continue
        print("_________________________________________")
        
        if opcao == 1:
            pedir_pizza()
        elif opcao == 2:
            cardapio()
        elif opcao == 3:
            contato()
        elif opcao == 0:
            print(f"{Fore.MAGENTA}{Style.BRIGHT}Saindo...")
            break
        else:
            print(f"{Fore.MAGENTA}{Style.BRIGHT}Opção desconhecida")

if __name__ == "__main__":
    main()
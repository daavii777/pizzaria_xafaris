
from dicionarios import pizzas, precos_pizza, bebidas, precos_bebidas, sobremesas, precos_sobremesas, tamanhos, precos_tamanhos
from colorama import init, Fore, Style
init(autoreset=True)

def mostrar_menu(opcoes, precos):
    for key, nome in opcoes.items():
        print(f"{key}- {nome:<35} {precos[key]:.2f}€")

def pedir_pizza():
    print()
    print(f"{Fore.RED}{Style.BRIGHT}ESCOLHA UMA OPÇÃO")
    print("1- Escolha uma pizza")
    print("2- Faça a sua pizza")
    
    while True:
        opcao = input(f"{Fore.RED}Escolha uma opção: ")
        if opcao in ["1", "2"]:
            break
        print(f"{Fore.MAGENTA}{Style.BRIGHT}Opção inválida, digite 1 ou 2.")
    
 
    #PIZZA PRONTA
    if opcao == "1":
        print()
        print(f"{Fore.RED}{Style.BRIGHT}PIZZAS:")
        mostrar_menu(pizzas, precos_pizza)
        sabor = input(f"{Fore.RED}Escolha uma pizza: ")
        print("_________________________________________")

        print(f"{Fore.RED}{Style.BRIGHT}BEBIDAS:")
        mostrar_menu(bebidas, precos_bebidas)
        bebida = input(f"{Fore.RED}Escolha uma bebida: ")
        print("_________________________________________")

        print(f"{Fore.RED}{Style.BRIGHT}SOBREMESAS:")
        mostrar_menu(sobremesas, precos_sobremesas)
        sobremesa = input(f"{Fore.RED}Escolha uma sobremesa: ")
        print("_________________________________________")

        total = precos_pizza[sabor] + precos_bebidas[bebida] + precos_sobremesas[sobremesa]

        print(f"{Fore.RED}{Style.BRIGHT}----- CONTA -----")
        print(f"Pizza: {pizzas[sabor]}")
        print(f"Bebida: {bebidas[bebida]}")
        print(f"Sobremesa: {sobremesas[sobremesa]}")
        print(f"Total: {total:.2f}€")

    #PIZZA PERSONALIZADA
    elif opcao == "2":
        print()
        print(f"{Fore.RED}{Style.BRIGHT}TAMANHOS:")
        mostrar_menu(tamanhos, precos_tamanhos)
        tamanho = input(f"{Fore.RED}Escolha o tamanho: ")
        print("_________________________________________")

        print(f"{Fore.RED}{Style.BRIGHT}Escolha até 3 sabores:")
        print(f"{Fore.RED}{Style.BRIGHT}Sabor 1:")
        mostrar_menu(pizzas, precos_pizza)
        sabor1 = input(f"{Fore.RED}> ")
        print("_________________________________________")

        print(f"{Fore.RED}{Style.BRIGHT}Sabor 2 (ou 10 para nenhum):")
        mostrar_menu(pizzas, precos_pizza)
        sabor2 = input(f"{Fore.RED}> ")
        print("_________________________________________")

        print(f"{Fore.RED}{Style.BRIGHT}Sabor 3 (ou 10 para nenhum):")
        mostrar_menu(pizzas, precos_pizza)
        sabor3 = input(f"{Fore.RED}> ")
        print("_________________________________________")


        print(f"{Fore.RED}{Style.BRIGHT}BEBIDAS:")
        mostrar_menu(bebidas, precos_bebidas)
        bebida = input(f"{Fore.RED}> ")
        print("_________________________________________")

        print(f"{Fore.RED}{Style.BRIGHT}SOBREMESAS:")
        mostrar_menu(sobremesas, precos_sobremesas)
        sobremesa = input(f"{Fore.RED}> ")
        print("_________________________________________")

        total = (
            precos_tamanhos[tamanho] +
            precos_pizza[sabor1] +
            precos_pizza[sabor2] +
            precos_pizza[sabor3] +
            precos_bebidas[bebida] +
            precos_sobremesas[sobremesa]
        )

        print(f"{Fore.RED}{Style.BRIGHT}----- CONTA -----")
        print(f"Tamanho: {tamanhos[tamanho]}")
        print(f"Pizza(s): {pizzas[sabor1]}, {pizzas[sabor2]}, {pizzas[sabor3]}")
        print(f"Bebida: {bebidas[bebida]}")
        print(f"Sobremesa: {sobremesas[sobremesa]}")
        print(f"Total: {total:.2f}€")

    else:
        print(f"{Fore.MAGENTA}{Style.BRIGHT}Opção inválida.") 



def cardapio():
    print()
    print(f"{Fore.RED}_________________CARDÁPIO___________________")
    print(f"{Fore.RED}{Style.BRIGHT}TAMANHOS:")
    print("1- Pequena   (24 cm - 4 fatias)           8,90€")
    print("2- Média     (30 cm - 6 fatias)           12,90€")
    print("3- Grande    (35 cm - 8 fatias)           16,90€")
    print("4- Família   (40 cm - 12 fatias)          22,90€")
    print(f"{Fore.RED}_______________________________________________")
    
    print(f"{Fore.RED}{Style.BRIGHT}PIZZAS:") 
    print("1- Calabresa                              11,99€")
    print("2- Frango com Catupiry                    12,99€")
    print("3- Portuguesa                             10,99€")
    print("4- Marguerita                             9,99€")
    print("5- Frango com Bacon                       12,99€")
    print("6- Quatro Queijos                         11,99€")
    print("7- Vegetariana                            10,99€")
    print("8- Pepperoni                              10,99€")
    print("9- Napolitana                             11,99€")
    print(f"{Fore.RED}_______________________________________________")
    
    print(f"{Fore.RED}{Style.BRIGHT}BEBIDAS:")
    print("1- Água 50cl                              1,50€")
    print("2- Água com gás 50cl                      1,80€")
    print("3- Refrigerante lata 33cl (Coca)          2,50€")
    print("4- Refrigerante 1,5L                      4,90€")
    print("5- Ice Tea lata 33cl                      2,70€")
    print("6- Sumo de laranja natural (copo 30cl)    3,90€")
    print("7- Cerveja Super Bock / Sagres 33cl       3,00€")
    print("8- Garrafa de vinho tinto casa 75cl       14,90€")
    print(f"{Fore.RED}_______________________________________________")

    print(f"{Fore.RED}{Style.BRIGHT}SOBREMESAS:")
    print("1- Cheesecake                             6,20€")
    print("2- Pastel de nata (unidade)               1,80€")
    print("3- Mousse de chocolate                    4,90€")
    print("4- Fatia de bolo do dia                   4,50€")
    print(f"{Fore.RED}_______________________________________________")
    
def contato():
    print(f"{Fore.YELLOW}{Style.BRIGHT}TELEFONE/WHATSAPP: +55 (62) 9 9643-2718")
    print(f"{Fore.YELLOW}{Style.BRIGHT}UBEREATS, IFOOD, BOLT: PIZZARIA XAFARIS")
    return

    
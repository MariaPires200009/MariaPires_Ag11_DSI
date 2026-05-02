from colorama import Fore, Style

nivel_agua = [25, 35, 45, 55, 65, 75, 95]

for nivel in nivel_agua:
    if nivel <= 20:
        print('Nível 1:',Fore.RED + 'Muito baixo(Crítico)'+Style.RESET_ALL)

    elif nivel <= 40:
        print('Nível 2:',Fore.YELLOW + 'Baixo'+Style.RESET_ALL)

    elif nivel <= 60:
        print('Nível 3:',Fore.GREEN + 'Médio'+Style.RESET_ALL)

    elif nivel <= 80:
        print('Nível 4:', Fore.CYAN + 'Alto'+Style.RESET_ALL)

    else:
        print('Nível 5:', Fore.BLUE + 'Muito alto(Alerta)'+Style.RESET_ALL)

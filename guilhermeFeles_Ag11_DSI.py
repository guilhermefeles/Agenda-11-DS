from colorama import init, Fore, Style

init()

niveis = [
    (1, "Muito baixo (crítico)", Fore.RED),
    (2, "Baixo",                 Fore.YELLOW),
    (3, "Médio",                 Fore.GREEN),
    (4, "Alto",                  Fore.CYAN),
    (5, "Muito alto (alerta)",   Fore.BLUE),
]
nivel_atual = 4  # simula o reservatório em nível Alto

numero, situacao, cor = niveis[nivel_atual - 1]

resultado = (f'{cor}Nível {numero}: {situacao}{Style.RESET_ALL}')

print(f"""
{"-" * 40}
{resultado}
{"-" * 40}
""")

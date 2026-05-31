from colorama import Fore, Style, init

# Inicializa o colorama
init(autoreset=True)

# Lista com os níveis do reservatório
niveis = [
    "Muito baixo (crítico)",
    "Baixo",
    "Médio",
    "Alto",
    "Muito alto (alerta)"
]

# Função para definir a cor conforme o nível
def definir_cor(nivel):
    if nivel == 0:
        return Fore.RED
    elif nivel == 1:
        return Fore.YELLOW
    elif nivel == 2:
        return Fore.GREEN
    elif nivel == 3:
        return Fore.CYAN
    elif nivel == 4:
        return Fore.BLUE
    else:
        return Fore.WHITE

# Simulação dos níveis
print("=== Monitoramento do Reservatório ===\n")

for i in range(len(niveis)):
    cor = definir_cor(i)
    print(cor + f"Nível {i+1}: {niveis[i]}")

# Reset do estilo 
print("\nSistema finalizado.")
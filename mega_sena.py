import random

print("=" * 40)
print("      GERADOR DE JOGOS - MEGA-SENA      ")
print("=" * 40)

def gerar_jogo_megasena():
    # 1. Sorteia 6 números aleatórios de 1 a 60 sem repetição
    jogo = random.sample(range(1, 61), 6)
    
    # 2. Ordena numericamente
    jogo.sort()
    
    # 3. Formata com dois dígitos (ex: 04, 15...)
    return [f"{n:02d}" for n in jogo]

# Gerar e exibir o jogo na tela
novo_jogo = gerar_jogo_megasena()
print("Seu jogo aleatório da Mega-Sena:\n")
print(" - ".join(novo_jogo))

print("\n" + "=" * 40)
print("          BOA SORTE NO SEU JOGO!         ")
print("=" * 40)

import random

print("=" * 40)
print("        GERADOR DE JOGOS - QUINA        ")
print("=" * 40)

def gerar_jogo_quina():
    # 1. Sorteia 5 números aleatórios de 1 a 80 sem repetição
    jogo = random.sample(range(1, 81), 5)
    
    # 2. Ordena numericamente
    jogo.sort()
    
    # 3. Formata com dois dígitos (ex: 03, 19...)
    return [f"{n:02d}" for n in jogo]

# Gerar e exibir o jogo na tela
novo_jogo = gerar_jogo_quina()
print("Seu jogo aleatório da Quina:\n")
print(" - ".join(novo_jogo))

print("\n" + "=" * 40)
print("          BOA SORTE NO SEU JOGO!         ")
print("=" * 40)

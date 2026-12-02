import random

print("=" * 40)
print("      GERADOR DE JOGOS - LOTOFÁCIL      ")
print("=" * 40)

def gerar_jogo_lotofacil():
    # 1. Cria a lista completa de dezenas (1 a 25)
    dezenas_completas = list(range(1, 26))
    
    # 2. Sorteia 15 números aleatórios sem repetição
    jogo = random.sample(dezenas_completas, 15)
    
    # 3. Ordena numericamente
    jogo.sort()
    
    # 4. Formata com dois dígitos (ex: 01, 02...)
    return [f"{n:02d}" for n in jogo]

# Gerar e exibir o jogo na tela
novo_jogo = gerar_jogo_lotofacil()
print("Seu jogo aleatório da Lotofácil:\n")

for i in range(0, len(novo_jogo), 5):
    linha = novo_jogo[i:i+5]
    print("  ".join(linha))

print("\n" + "=" * 40)
print("          BOA SORTE NO SEU JOGO!         ")
print("=" * 40)


# Lotomania

import random

print("=" * 40)
print("     GERADOR DE JOGOS - LOTOMANIA     ")
print("=" * 40)

# 1. Definição dos Quadrantes (100 representa o 00 da Lotomania)

# Quadrante A: números de 1 a 50 com final de 1 a 5
quadrante_A = [n for n in range(1, 101) if n <= 50 and (1 <= n % 10 <= 5)]

# Quadrante B: números de 1 a 50 com final 6, 7, 8, 9 ou 0
quadrante_B = [n for n in range(1, 101) if n <= 50 and (n % 10 >= 6 or n % 10 == 0)]

# Quadrante C: números de 51 a 100 com final de 1 a 5
quadrante_C = [n for n in range(1, 101) if n > 50 and (1 <= n % 10 <= 5)]

# Quadrante D: números de 51 a 100 com final 6, 7, 8, 9 ou 0
quadrante_D = [n for n in range(1, 101) if n > 50 and (n % 10 >= 6 or n % 10 == 0)]


def gerar_jogo_equilibrado():
    # Define a distribuição: dois quadrantes com 13 números e dois com 12 (Total = 50)
    qtds = [13, 13, 12, 12]
    random.shuffle(qtds) # Embaralha para alternar qual quadrante recebe mais números
    
    jogo = (
        random.sample(quadrante_A, qtds[0]) +
        random.sample(quadrante_B, qtds[1]) +
        random.sample(quadrante_C, qtds[2]) +
        random.sample(quadrante_D, qtds[3])
    )
    
    # Converte o 100 para o formato '00' da Lotomania e formata com dois dígitos
    jogo_formatado = [f"{n:02d}" if n != 100 else "00" for n in jogo]
    
    # Ordena as dezenas para ficar visualmente correto na tela
    return sorted(jogo_formatado, key=lambda x: 100 if x == "00" else int(x))


# Gerar e exibir um jogo de exemplo
novo_jogo = gerar_jogo_equilibrado()
print("Seu jogo da Lotomania formatado para o volante:\n")
for i in range(0, len(novo_jogo), 10):
    linha = novo_jogo[i:i+10]
    print(", ".join(linha))

print("\n" + "=" * 40)
print("          BOA SORTE NO SEU JOGO!         ")
print("=" * 40)
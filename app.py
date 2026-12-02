from flask import Flask, render_template, request
import random

app = Flask(__name__)

# --- LÓGICA DA LOTOMANIA (Seus Quadrantes) ---
quadrante_A = [n for n in range(1, 101) if n <= 50 and (1 <= n % 10 <= 5)]
quadrante_B = [n for n in range(1, 101) if n <= 50 and (n % 10 >= 6 or n % 10 == 0)]
quadrante_C = [n for n in range(1, 101) if n > 50 and (1 <= n % 10 <= 5)]
quadrante_D = [n for n in range(1, 101) if n > 50 and (n % 10 >= 6 or n % 10 == 0)]

def gerar_lotomania():
    qtds = [13, 13, 12, 12]
    random.shuffle(qtds)
    jogo = (
        random.sample(quadrante_A, qtds[0]) +
        random.sample(quadrante_B, qtds[1]) +
        random.sample(quadrante_C, qtds[2]) +
        random.sample(quadrante_D, qtds[3])
    )
    jogo_formatado = [f"{n:02d}" if n != 100 else "00" for n in jogo]
    return sorted(jogo_formatado, key=lambda x: 100 if x == "00" else int(x))

def gerar_lotofacil():
    return [f"{n:02d}" for n in sorted(random.sample(range(1, 26), 15))]

def gerar_megasena():
    return [f"{n:02d}" for n in sorted(random.sample(range(1, 61), 6))]

def gerar_quina():
    return [f"{n:02d}" for n in sorted(random.sample(range(1, 81), 5))]

# --- ROTAS DO SITE ---
@app.route("/", methods=["GET", "POST"])
def index():
    jogos_gerados = []
    loteria_selecionada = "megasena"
    quantidade = 1

    if request.method == "POST":
        loteria_selecionada = request.form.get("loteria")
        quantidade = min(max(int(request.form.get("quantidade", 1)), 1), 20)

        geradores = {
            "megasena": gerar_megasena,
            "lotofacil": gerar_lotofacil,
            "lotomania": gerar_lotomania,
            "quina": gerar_quina,
        }

        funcao_geradora = geradores.get(loteria_selecionada, gerar_megasena)
        jogos_gerados = [funcao_geradora() for _ in range(quantidade)]

    return render_template(
        "index.html",
        jogos=jogos_gerados,
        loteria=loteria_selecionada,
        quantidade=quantidade
    )

if __name__ == "__main__":
    app.run(debug=True)

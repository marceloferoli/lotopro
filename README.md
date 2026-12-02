# 🍀 LotoPro — Gerador Inteligente de Loterias

Aplicação web desenvolvida em **Python (Flask)** e **Bootstrap 5** para geração rápida de palpites das principais loterias da Caixa, com interface responsiva, geração em lote e exportação de jogos.

🔗 **Acesse o projeto online:** [LotoPro na Vercel](https://vercel.app)

---

## ✨ Funcionalidades

- **4 Modalidades Integradas:**
  - 🟢 **Mega-Sena:** Sorteio aleatório de 6 dezenas (01 a 60).
  - 🟣 **Lotofácil:** Sorteio aleatório de 15 dezenas (01 a 25).
  - 🟠 **Lotomania:** Distribuição equilibrada de 50 dezenas pelos **4 quadrantes** do volante (13-13-12-12).
  - 🔵 **Quina:** Sorteio aleatório de 5 dezenas (01 a 80).
- **Geração em Lote:** Crie de 1 a 20 jogos simultaneamente.
- **Exportação Prática:** Copie todos os jogos com um clique para a área de transferência ou baixe em arquivo `.txt` formatado.
- **Carregamento Instantâneo:** Bootstrap 5 hospedado localmente (`static/`), sem dependência de CDNs externas.

---

## 🛠️ Tecnologias Utilizadas

- **Backend:** Python 3, Flask
- **Frontend:** HTML5, CSS3, Bootstrap 5, JavaScript (Clipboard API & Blob)
- **Deploy:** Vercel (Serverless Python)

---

## 🚀 Como rodar localmente

```bash
# 1. Clone o repositório
git clone https://github.com
cd lotopro

# 2. Crie e ative o ambiente virtual
python -m venv .venv
source .venv/bin/activate  # Linux/macOS

# 3. Instale as dependências e inicie o servidor
pip install -r requirements.txt
python app.py
```

Acesse `http://127.0.0.1:5000` no seu navegador.

---

## 📄 Aviso Legal

Os números são gerados de forma independente exclusivamente para fins recreativos e de estudo. Jogue com responsabilidade.

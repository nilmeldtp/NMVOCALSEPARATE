# NMSTEMS 🎧

**Separador de voz e instrumentos com inteligência artificial**, com equalizador e masterização.
Gratuito, por Nilson Mello (NilMel DTP).

> ## ⚠️ ATENÇÃO
> **Este app NÃO roda direto pelo GitHub.** Não há versão on-line.
> Você precisa **baixar para o seu computador**, **instalar o Python** e rodar localmente, seguindo os passos abaixo.

## ✨ O que ele faz
- Separa a música em voz + instrumental, em 4 faixas ou em 6 faixas (com guitarra e piano)
- Baixa as faixas separadas em WAV 24 bits, uma a uma ou em ZIP
- Volume e mudo por faixa, equalizador e masterização
- Sua música não sai do seu computador

## 💻 Requisitos
- Windows 10 ou 11, 64 bits
- Python 3.10, 3.11 ou 3.12 (recomendado: **3.11**)
- Internet na instalação e no primeiro uso de cada modo (são alguns GB)
- Alguns GB livres no disco

## 🚀 Passo a passo

### 1. Baixe o programa
Nesta página, clique no botão verde **Code** e depois em **Download ZIP**.

### 2. Extraia o ZIP
Botão direito no arquivo > **Extrair tudo**. Não rode o programa de dentro do ZIP.

### 3. Instale o Python
1. Acesse [Python 3.11.9](https://www.python.org/downloads/release/python-3119/)
2. Baixe o **Windows installer (64-bit)**
3. Na primeira tela, marque **Add python.exe to PATH**
4. Clique em **Install Now**

### 4. Rode o programa
Abra a pasta extraída e dê dois cliques em **`INICIAR.bat`**.
Na primeira vez ele instala tudo sozinho. Pode demorar bastante.

### 5. Use
O navegador abre em `http://127.0.0.1:5000`.
Escolha a música, o tipo de separação e clique em **SEPARAR**.

**Não feche a janela preta** enquanto estiver usando.

## 🛠️ Problemas comuns
| Problema | Solução |
|---|---|
| Falha na instalação | Confira a versão do Python (3.13 ou mais nova não serve), apague a pasta `venv` e rode de novo |
| Página não abre | Digite `http://127.0.0.1:5000` no navegador com a janela preta aberta |
| Demora muito | É normal sem placa de vídeo. Espere alguns minutos |
| "Não foi possível separar" | Veja o arquivo `log.txt` dentro da pasta `saidas` |

## 📌 Créditos
Separação feita com o [Demucs](https://github.com/facebookresearch/demucs).
Programa desenvolvido por Nilson Mello, com auxílio da IA Claude.

## 📲 Contato
- Instagram: [@nilmeldtp](https://instagram.com/nilmeldtp)
- GitHub: [nilmeldtp](https://github.com/nilmeldtp)

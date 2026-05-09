# 📸 Instagram Comments Scraper — via API

> 🇧🇷 [Português](#português) | 🇺🇸 [English](#english)

## Português

Scraper de comentários do Instagram que funciona **100% via API interna**, sem necessidade de login, sem Selenium, sem browser automatizado. Rápido, leve e direto ao ponto.

---

## ✅ Características

- **Sem login** — não requer conta do Instagram nem cookies de sessão autenticada
- **Sem Selenium** — não abre navegador, não simula cliques, zero overhead de WebDriver
- **Via API** — usa diretamente a API GraphQL interna do Instagram (`/graphql/query`)
- **Rápido** — paginação automática com `curl_cffi` impersonando Chrome, sem delays artificiais
- **Saída simples** — salva os comentários em `.txt` no formato `username:comentário`

---

## 📋 Pré-requisitos

- Python **3.8+**
- pip
- Curl_cffi

---

## 🚀 Instalação

**1. Clone o repositório:**

```bash
git clone https://github.com/uandersonpsantos/InstagramCommentsScraperApi
```

**2. (Opcional, mas recomendado) Crie um ambiente virtual:**

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate
```

**3. Instale as dependências:**

```bash
pip install -r requirements.txt
```

---

## 🛠️ Como usar

Execute o script principal:

```bash
python main.py
```

Quando solicitado, cole a URL do post ou reel do Instagram:

```
URL: https://www.instagram.com/p/XXXXXXXXXXX/
```

### Exemplo de execução

```
URL: https://www.instagram.com/p/ABC123xyz/
Fetching page for shortcode: ABC123xyz
lsd=AbCdEfGhIj... csrf=AbCdEfGhIj...
Fetching comments page 1...
  Got 12 comments (total: 12)
Fetching comments page 2...
  Got 12 comments (total: 24)
...
Saved 87 comments to comments_ABC123xyz.txt
```

### Arquivo de saída

O resultado é salvo automaticamente na mesma pasta com o nome `comments_<shortcode>.txt`:

```
usuario1:Que foto incrível!
usuario2:Amei demais 🔥
usuario3:Parabéns!
```

---

## 📦 Dependências

| Pacote | Versão | Descrição |
|---|---|---|
| `curl_cffi` | 0.15.0 | Requisições HTTP com impersonação de navegador |
| `certifi` | 2026.4.22 | Certificados SSL |
| `cffi` | 2.0.0 | Interface C para Python (dep. de curl_cffi) |
| `rich` | 15.0.0 | Output formatado no terminal |

---

## ⚠️ Aviso Legal

> Este projeto foi desenvolvido **exclusivamente para fins educacionais e de estudo**.  
> O autor **não se responsabiliza** pelo uso indevido, abusivo ou que viole os [Termos de Uso do Instagram](https://help.instagram.com/581066165581870).  
> Use com responsabilidade.

---
---

## English

# 📸 Instagram Comments Scraper — via API

Instagram comments scraper that works **100% via internal API**, no login required, no Selenium, no automated browser. Fast, lightweight and straight to the point.

---

## ✅ Features

- **No login** — does not require an Instagram account or authenticated session cookies
- **No Selenium** — no browser opened, no click simulation, zero WebDriver overhead
- **Via API** — directly uses Instagram's internal GraphQL API (`/graphql/query`)
- **Fast** — automatic pagination with `curl_cffi` impersonating Chrome, no artificial delays
- **Simple output** — saves comments to `.txt` in `username:comment` format

---

## 📋 Requirements

- Python **3.8+**
- pip
- Curl_cffi

---

## 🚀 Installation

**1. Clone the repository:**

```bash
git clone https://github.com/uandersonpsantos/InstagramCommentsScraperApi
```

**2. (Optional, but recommended) Create a virtual environment:**

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate
```

**3. Install dependencies:**

```bash
pip install -r requirements.txt
```

---

## 🛠️ How to use

Run the main script:

```bash
python main.py
```

When prompted, paste the URL of the Instagram post or reel:

```
URL: https://www.instagram.com/p/XXXXXXXXXXX/
```

### Example run

```
URL: https://www.instagram.com/p/ABC123xyz/
Fetching page for shortcode: ABC123xyz
lsd=AbCdEfGhIj... csrf=AbCdEfGhIj...
Fetching comments page 1...
  Got 12 comments (total: 12)
Fetching comments page 2...
  Got 12 comments (total: 24)
...
Saved 87 comments to comments_ABC123xyz.txt
```

### Output file

The result is automatically saved in the same folder as `comments_<shortcode>.txt`:

```
user1:What an amazing photo!
user2:Love it so much 🔥
user3:Congratulations!
```

---

## 📦 Dependencies

| Package | Version | Description |
|---|---|---|
| `curl_cffi` | 0.15.0 | HTTP requests with browser impersonation |
| `certifi` | 2026.4.22 | SSL certificates |
| `cffi` | 2.0.0 | C interface for Python (curl_cffi dep.) |
| `rich` | 15.0.0 | Formatted terminal output |

---

## ⚠️ Legal Disclaimer

> This project was developed **exclusively for educational and study purposes**.  
> The author **takes no responsibility** for misuse, abuse, or any violation of [Instagram's Terms of Use](https://help.instagram.com/581066165581870).  
> Use responsibly.
=======
# InstagramCommentsScraperApi
Instagram comments scraper using the internal GraphQL API — no login, no Selenium, fast and lightweight. 🔍

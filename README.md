<div align="center">

# 🎵 YouTube → MP3

**Baixe o áudio dos seus vídeos favoritos do YouTube em segundos**

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=flat&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

[Funcionalidades](#-funcionalidades) •
[Instalação](#-instalação) •
[Uso](#-como-usar) •
[Tecnologias](#-tecnologias)

</div>

---

## 📖 Sobre o projeto

**YouTube MP3 Download Web** é uma aplicação web simples e elegante que permite converter vídeos do YouTube em arquivos MP3. Cole o link, clique em converter e baixe o áudio — sem complicação.

![Preview](https://img.shields.io/badge/Interface-moderna_e_responsiva-ff0040?style=for-the-badge)

---

## ✨ Funcionalidades

- 🔗 **Suporte a múltiplos formatos** — `youtube.com/watch?v=...` e `youtu.be/...`
- 🎧 **Conversão automática** — extrai apenas o áudio em MP3
- 📂 **Downloads organizados** — arquivos salvos na pasta `Downloads/`
- 🎨 **Interface minimalista** — design com tema personalizado
- ⚡ **Rápido e leve** — usando FastAPI e PytubeFix

---

## 🛠 Instalação

### Pré-requisitos

- Python 3.9 ou superior
- [FFmpeg](https://ffmpeg.org/download.html) instalado no sistema (necessário para conversão de áudio)

### Passos

```bash
# Clone o repositório
git clone https://github.com/sidsan97/youtube-mp3-download-web.git
cd youtube-mp3-download-web

# Crie um ambiente virtual (recomendado)
python -m venv venv
venv\Scripts\activate   # Windows
# source venv/bin/activate   # Linux/macOS

# Instale as dependências
pip install fastapi uvicorn pytubefix moviepy
```

### Dependências principais

| Pacote    | Descrição                    |
|-----------|------------------------------|
| FastAPI   | Framework web de alta performance |
| Uvicorn   | Servidor ASGI                |
| PytubeFix | Download de vídeos do YouTube |
| MoviePy   | Extração de áudio do vídeo   |

---

## 🚀 Como usar

1. Inicie o servidor:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

ou

fastapi dev main.py

2. Acesse no navegador: **http://localhost:8000**

3. Cole o link do vídeo do YouTube no campo de entrada

4. Clique em **Converter para MP3**

5. O arquivo será baixado automaticamente na pasta `Downloads/` do projeto em ambiente local.

---

## 📁 Estrutura do projeto

```
youtube-mp3-download-web/
├── main.py                 # Aplicação FastAPI e rotas
├── resources/
│   ├── css/
│   │   └── index.css       # Estilos da interface
│   └── views/
│       └── index.html      # Página principal
├── services/
│   └── PytubeService.py    # Lógica de download e conversão
├── Downloads/              # Arquivos MP3 baixados
└── README.md
```

---

## 🧩 Tecnologias

- **Backend:** [FastAPI](https://fastapi.tiangolo.com)
- **Download:** [PytubeFix](https://github.com/JuanBindez/pytubefix)
- **Conversão:** [MoviePy](https://zulko.github.io/moviepy/)
- **Frontend:** HTML5, CSS3, JavaScript vanilla

---

## ⚠️ Aviso legal

Este projeto é para fins **educacionais e de uso pessoal**. Respeite os direitos autorais e os termos de serviço do YouTube. Baixe apenas conteúdo que você tem permissão para usar.

---

## 📄 Licença

Distribuído sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais informações.

---

<div align="center">

Feito com ♥ e Python

</div>

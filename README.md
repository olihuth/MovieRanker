# 🎬 Movie Ranker

Movie Ranker é um projeto web pessoal para classificar filmes.

Ele lê um arquivo `ratings.csv` exportado do IMDb, busca os pôsteres dos filmes usando a API do TMDb e, em seguida, usa um algoritmo de ordenação (Merge Sort) com entrada humana para gerar um ranking pessoal de filmes através de comparações par-a-par.

## Stack de Tecnologia

* **Backend:** Python 3, FastAPI, SQLAlchemy
* **Frontend:** React (com Vite), Axios
* **Banco de Dados:** SQLite
* **APIs Externas:** TMDb (The Movie Database)

---

## 🚀 Como Rodar o Projeto

### Pré-requisitos

* [Python 3.10+](https://www.python.org/)
* [Node.js (LTS)](https://nodejs.org/en/)
* Uma chave de API (v3) do [TMDb](https://www.themoviedb.org/settings/api)

---

### 1. Configuração do Backend

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/SEU_USUARIO/SEU_REPO.git](https://github.com/SEU_USUARIO/SEU_REPO.git)
    cd SEU_REPO
    ```

2.  **Crie e ative um ambiente virtual (Python):**
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Instale as dependências do Python:**
    ```bash
    pip install -r requirements.txt 
    ```
    *(Nota: Precisaremos criar este arquivo!)*

4.  **Configure as variáveis de ambiente:**
    * Copie o template: `copy .env.example .env`
    * Abra o arquivo `.env` e adicione sua chave de API do TMDb:
        `TMDB_API_KEY=sua_chave_aqui`

5.  **Prepare seus dados:**
    * Exporte seu `ratings.csv` do IMDb.
    * Coloque o arquivo `ratings.csv` na pasta raiz do projeto.

6.  **Popule o banco de dados:**
    * Execute o script de ingestão:
    ```bash
    python ingest.py
    ```

7.  **Inicie o servidor do Backend:**
    ```bash
    uvicorn main:app --reload
    ```
    * A API estará rodando em `http://127.0.0.1:8000`

---

### 2. Configuração do Frontend

1.  **Abra um novo terminal.**

2.  **Navegue até a pasta do frontend e instale as dependências:**
    ```bash
    cd frontend
    npm install
    ```

3.  **Inicie o servidor de desenvolvimento do Frontend:**
    ```bash
    npm run dev
    ```
    * O site estará disponível em `http://localhost:5173`
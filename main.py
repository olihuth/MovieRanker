# Em main.py
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from typing import List
from fastapi.middleware.cors import CORSMiddleware
import asyncio

# --- MUDANÇA 1: Importar a nova ferramenta ---
from fastapi.concurrency import run_in_threadpool 

import crud
import models
import schemas
from models import SessionLocal, engine

models.criar_banco()
app = FastAPI(
    title="Movie Ranker API",
    description="API para o projeto pessoal de ranking de filmes.",
    version="0.1.0"
)

# --- Configuração do CORS (igual a antes) ---
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Endpoints (O resto é igual) ---

@app.get("/")
def read_root():
    return {"message": "Bem-vindo ao Movie Ranker API!"}

@app.get("/api/filmes/", response_model=List[schemas.Filme])
def read_filmes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    filmes = crud.get_filmes(db, skip=skip, limit=limit)
    return filmes

# --- MUDANÇA PRINCIPAL AQUI ---
@app.get("/api/filmes/para-ranking/", response_model=List[schemas.Filme])
async def read_filmes_para_ranking(nota: int = 8, db: Session = Depends(get_db)):
    """
    Retorna todos os filmes com nota >= [nota].
    Busca pôsteres faltantes usando 'requests' em um threadpool.
    """
    
    filmes_db = crud.get_filmes_para_ranking(db, nota_minima=nota)
    
    tarefas_de_busca = []
    filmes_para_atualizar = []

    for filme in filmes_db:
        if not filme.url_poster:
            
            # --- MUDANÇA 2: Como agendamos a tarefa ---
            # Em vez de chamar 'crud.get_poster_url_do_tmdb()',
            # dizemos ao FastAPI para rodar a função 'sync' em uma thread.
            tarefas_de_busca.append(
                run_in_threadpool(crud.get_poster_url_do_tmdb_sync, filme_id=filme.id)
            )
            # ----------------------------------------------
            
            filmes_para_atualizar.append(filme)

    # O 'asyncio.gather' funciona do mesmo jeito!
    # Ele vai esperar todas as 'threads' terminarem.
    if tarefas_de_busca:
        print(f"Buscando {len(tarefas_de_busca)} pôsteres (via 'requests' em threads)...")
        
        urls_dos_posters = await asyncio.gather(*tarefas_de_busca)
        
        for filme, url in zip(filmes_para_atualizar, urls_dos_posters):
            if url:
                filme.url_poster = url 
        
        db.commit() 
        print("Pôsteres salvos no banco de dados.")

    return filmes_db
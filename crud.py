# Em crud.py
import requests 
import os 
from dotenv import load_dotenv
from sqlalchemy.orm import Session
import models

# --- Configuração (igual a antes) ---
load_dotenv()
TMDB_API_KEY = os.getenv("TMDB_API_KEY")

TMDB_FIND_URL = "https://api.themoviedb.org/3/find/"
TMDB_IMAGE_BASE_URL = "https://image.tmdb.org/t/p/w500"

# --- Funções CRUD ---

def get_filmes(db: Session, skip: int = 0, limit: int = 100):
    # Vamos adicionar o filtro aqui também, por consistência
    return db.query(models.Filme)\
             .filter(models.Filme.title_type == 'Movie')\
             .offset(skip).limit(limit).all()

# --- AQUI ESTÁ A MUDANÇA PRINCIPAL ---
def get_filmes_para_ranking(db: Session, nota_minima: int = 8):
    return db.query(models.Filme)\
             .filter(models.Filme.my_rating >= nota_minima)\
             .filter(models.Filme.title_type == 'Movie')\
             .order_by(models.Filme.title)\
             .all()
# ------------------------------------

def get_filme_por_id(db: Session, filme_id: str):
    return db.query(models.Filme)\
             .filter(models.Filme.id == filme_id)\
             .first()

# --- FUNÇÃO DE BUSCA (com 'requests', igual à etapa anterior) ---
def get_poster_url_do_tmdb_sync(filme_id: str) -> str | None:
    """
    Busca a URL do pôster na TMDb API (usando 'requests' síncrono).
    """
    if not TMDB_API_KEY:
        print("ERRO: Chave da TMDb (TMDB_API_KEY) não encontrada no .env")
        return None

    try:
        url = f"{TMDB_FIND_URL}{filme_id}"
        params = {"api_key": TMDB_API_KEY, "external_source": "imdb_id"}
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status() 
        
        data = response.json()
        
        if data.get("movie_results") and len(data["movie_results"]) > 0:
            poster_path = data["movie_results"][0].get("poster_path")
            
            if poster_path and poster_path != "N/A":
                return f"{TMDB_IMAGE_BASE_URL}{poster_path}"
            else:
                print(f"AVISO: Pôster não encontrado (path vazio) para {filme_id}")
                return None
        else:
            print(f"AVISO: Filme {filme_id} não encontrado no TMDb.")
            return None

    except requests.exceptions.RequestException as e:
        print("="*50)
        print(f"ERRO DE REDE (requests) ao buscar {filme_id}.")
        print(f"Detalhe do Erro: {e}")
        print("="*50)
        return None
    except Exception as e:
        print(f"ERRO INESPERADO (sync) para {filme_id}: {e}")
        return None
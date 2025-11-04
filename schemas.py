# Em schemas.py
from pydantic import BaseModel
from typing import Optional

# Este é o "molde" base para um filme
# Note como ele é parecido com o 'models.py', mas para a API
class FilmeBase(BaseModel):
    title: str
    original_title: Optional[str] = None
    title_type: str
    directors: Optional[str] = None
    year: int
    release_date: Optional[str] = None
    my_rating: int
    imdb_rating: Optional[float] = None
    num_votes: Optional[int] = None
    date_rated: Optional[str] = None
    genres: Optional[str] = None
    runtime_min: Optional[int] = None
    url: Optional[str] = None
    url_poster: Optional[str] = None

# Este é o "molde" que usaremos para ENVIAR dados (ler do banco)
# Ele inclui o 'id' e uma configuração especial
class Filme(FilmeBase):
    id: str  # 'const' do IMDb

    class Config:
        from_attributes = True # Permite que o Pydantic leia o modelo SQLAlchemy
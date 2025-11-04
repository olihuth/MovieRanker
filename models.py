# Em models.py
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

# 1. Configuração do Banco de Dados
DATABASE_URL = "sqlite:///./filmes.db"
Base = declarative_base()
engine = create_engine(DATABASE_URL, echo=False) # Mudei para echo=False para não poluir o terminal
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 2. Definição da Tabela 'Filmes'
class Filme(Base):
    __tablename__ = "filmes"

    # Colunas do seu CSV do IMDb
    id = Column(String, primary_key=True, index=True) # 'const'
    title = Column(String)
    original_title = Column(String, nullable=True)
    title_type = Column(String)
    directors = Column(String, nullable=True)
    year = Column(Integer)
    release_date = Column(String, nullable=True)
    my_rating = Column(Integer)
    imdb_rating = Column(Float, nullable=True)
    num_votes = Column(Integer, nullable=True)
    date_rated = Column(String, nullable=True)
    genres = Column(String, nullable=True)
    runtime_min = Column(Integer, nullable=True)
    url = Column(String, nullable=True)
    url_poster = Column(String, nullable=True) # (Este provavelmente não está no CSV, mas o deixamos para o futuro)

# 3. Função para criar o banco
def criar_banco():
    Base.metadata.create_all(bind=engine)
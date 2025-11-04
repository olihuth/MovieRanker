# Em ingest.py
import pandas as pd
from models import SessionLocal, Filme, criar_banco

# IMPORTANTE: Coloque o nome correto do seu arquivo CSV
ARQUIVO_CSV = "ratings.csv" 

def carregar_dados():
    try:
        df = pd.read_csv(ARQUIVO_CSV)
    except FileNotFoundError:
        print(f"Erro: Arquivo '{ARQUIVO_CSV}' não encontrado.")
        print(f"Por favor, baixe o CSV do IMDb e coloque-o na pasta '{ARQUIVO_CSV}'.")
        return

    # ==================== PARTE CRÍTICA ====================
    # Verifique se os nomes das colunas à ESQUERDA (ex: 'Const')
    # batem EXATAMENTE com os nomes no seu arquivo CSV.
    # Os nomes à DIREITA (ex: 'id') devem bater com o 'models.py'.
    
    colunas_para_renomear = {
        'Const': 'id',
        'Title': 'title',
        'Original Title': 'original_title',
        'Title Type': 'title_type',
        'Directors': 'directors',
        'Year': 'year',
        'Release Date (YYYY-MM-DD)': 'release_date', # Verifique este nome
        'Your Rating': 'my_rating',
        'IMDb Rating': 'imdb_rating',
        'Num Votes': 'num_votes',
        'Date Rated': 'date_rated', # Verifique este nome
        'Genres': 'genres',
        'Runtime (mins)': 'runtime_min', # Verifique este nome
        'URL': 'url'
        # A coluna 'url_poster' provavelmente não está no CSV.
        # Ela ficará 'null' no banco, o que é perfeito.
    }
    
    try:
        # Renomeia as colunas do CSV para as colunas do Banco
        df = df.rename(columns=colunas_para_renomear)
    except KeyError as e:
        print(f"Erro: A coluna esperada {e} não foi encontrada no CSV.")
        print("Verifique o mapeamento 'colunas_para_renomear' em 'ingest.py' e os cabeçalhos do seu CSV.")
        return

    # Pega apenas as colunas que nosso modelo 'Filme' espera
    # Isso é dinâmico, vai pegar todas as colunas que você definiu em 'models.py'
    colunas_db = [col.name for col in Filme.__table__.columns]
    
    # Filtra o DataFrame para ter apenas as colunas que existem no nosso modelo
    colunas_para_manter = [col for col in df.columns if col in colunas_db]
    df_final = df[colunas_para_manter]

    # Conectar ao banco
    db = SessionLocal()
    
    print(f"Iniciando a ingestão de dados do arquivo '{ARQUIVO_CSV}'...")
    
    # Limpar a tabela antes de inserir (útil para re-executar o script)
    db.query(Filme).delete()
    db.commit()
    print("Tabela 'filmes' limpa (se existia).")
    
    try:
        # Converter o DataFrame para uma lista de dicionários e inserir
        registros = df_final.to_dict(orient='records')
        
        # Insere todos os registros de uma vez
        db.bulk_insert_mappings(Filme, registros)
        
        db.commit()
        print(f"SUCESSO! {len(registros)} filmes foram inseridos no banco.")
        
    except Exception as e:
        print(f"Ocorreu um erro durante a ingestão: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    print("Criando tabelas no banco de dados (se não existirem)...")
    criar_banco()
    
    print("Iniciando o script de ingestão...")
    carregar_dados()
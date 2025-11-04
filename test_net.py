# Em test_net.py
import requests
import os
from dotenv import load_dotenv

# Carrega a chave do .env
load_dotenv()
TMDB_API_KEY = os.getenv("TMDB_API_KEY")

if not TMDB_API_KEY:
    print("ERRO: Não consegui encontrar a TMDB_API_KEY no seu .env")
    exit()

print("--- Verificando Variáveis de Ambiente de Proxy (se houver) ---")
print(f"HTTP_PROXY: {os.getenv('HTTP_PROXY')}")
print(f"HTTPS_PROXY: {os.getenv('HTTPS_PROXY')}")
print("-------------------------------------------------------------\n")

# URL de teste (Um Sonho de Liberdade - tt0111161)
url = f"https://api.themoviedb.org/3/find/tt0111161?api_key={TMDB_API_KEY}&external_source=imdb_id"

# --- Teste 1: Padrão (com verificação SSL) ---
print("--- Teste 1: Tentativa de conexão PADRÃO (com SSL) ---")
try:
    response = requests.get(url, timeout=10) # 10 segundos de timeout
    print(f"SUCESSO! Status: {response.status_code}")
    print(f"Resposta JSON: {response.json()}")
except requests.exceptions.ConnectionError as e:
    print("FALHA: Erro de Conexão (Padrão).")
    print(f"Detalhe do Erro: {e}")
except requests.exceptions.Timeout:
    print("FALHA: A conexão expirou (Timeout).")
except Exception as e:
    print(f"FALHA: Erro Inesperado (Padrão): {e}")

print("\n" + "="*50 + "\n")

# --- Teste 2: Sem Verificação SSL (Inseguro, apenas para diagnóstico) ---
print("--- Teste 2: Tentativa de conexão SEM VERIFICAÇÃO SSL ---")
print("AVISO: Desabilitando verificação SSL. Não faça isso em produção.")
try:
    # Desabilita os avisos de "conexão insegura"
    requests.packages.urllib3.disable_warnings() 
    
    response = requests.get(url, verify=False, timeout=10) # A MUDANÇA ESTÁ AQUI
    print(f"SUCESSO! Status: {response.status_code}")
    print(f"Resposta JSON: {response.json()}")
except requests.exceptions.ConnectionError as e:
    print("FALHA: Erro de Conexão (Mesmo sem SSL).")
    print(f"Detalhe do Erro: {e}")
except requests.exceptions.Timeout:
    print("FALHA: A conexão expirou (Timeout).")
except Exception as e:
    print(f"FALHA: Erro Inesperado (Sem SSL): {e}")
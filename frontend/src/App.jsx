// Em frontend/src/App.jsx

import { useState, useEffect, useRef } from 'react';
import axios from 'axios';
import './App.css';
import FilmeCard from './FilmeCard.jsx';

// --- Constantes e Funções de Cache ---
const CACHE_KEY = 'movieRankerCache';

// Gera uma chave única e consistente para um par de filmes
const getPairKey = (idA, idB) => {
  // Ordena os IDs para que (A vs B) e (B vs A) sejam a mesma chave
  return [idA, idB].sort().join('-'); 
};

// Carrega o cache do localStorage
const carregarCache = () => {
  try {
    const dados = localStorage.getItem(CACHE_KEY);
    return dados ? JSON.parse(dados) : {};
  } catch (e) {
    console.error("Erro ao carregar cache", e);
    return {};
  }
};

// Salva o cache no localStorage
const salvarCache = (cache) => {
  localStorage.setItem(CACHE_KEY, JSON.stringify(cache));
};
// --- Fim das Funções de Cache ---


// --- Lógica do Algoritmo de Ranking (Human Merge Sort) ---

// Carrega o cache UMA VEZ quando o script é lido
const cacheDeDecisoes = carregarCache();

// Função comparadora ATUALIZADA para usar o cache
const comparadorHumano = async (filmeA, filmeB, setConfronto) => {
  
  // 1. Verifica o cache
  const key = getPairKey(filmeA.id, filmeB.id);
  const vencedorCacheadoId = cacheDeDecisoes[key];

  if (vencedorCacheadoId) {
    // 2. Se achou no cache, retorna o vencedor imediatamente
    return vencedorCacheadoId === filmeA.id ? filmeA : filmeB;
  }

  // 3. Se não achou, faz a pergunta ao usuário
  return new Promise((resolve) => {
    setConfronto({
      filmes: [filmeA, filmeB],
      
      resolver: (vencedor) => {
        // 4. Salva a decisão no cache
        cacheDeDecisoes[key] = vencedor.id;
        salvarCache(cacheDeDecisoes); // Salva no localStorage

        setConfronto(null); // Limpa o confronto
        resolve(vencedor);  // Resolve a promessa
      }
    });
  });
};

// As funções 'merge' e 'mergeSort' não precisam de NENHUMA MUDANÇA
// Elas continuam 'async' e vão naturalmente pausar ou avançar
// dependendo do 'comparadorHumano'

const merge = async (esquerda, direita, setConfronto, setStats) => {
  const arrFinal = [];
  let i = 0;
  let j = 0;

  while (i < esquerda.length && j < direita.length) {
    const vencedor = await comparadorHumano(esquerda[i], direita[j], setConfronto);
    
    // Atualiza estatísticas (só se não estava no cache)
    setStats(s => ({ ...s, feitos: s.feitos + 1 }));

    if (vencedor.id === esquerda[i].id) {
      arrFinal.push(esquerda[i]);
      i++;
    } else {
      arrFinal.push(direita[j]);
      j++;
    }
  }

  while (i < esquerda.length) arrFinal.push(esquerda[i++]);
  while (j < direita.length) arrFinal.push(direita[j++]);
  return arrFinal;
};

const mergeSort = async (arr, setConfronto, setStats) => {
  if (arr.length <= 1) return arr;

  const meio = Math.floor(arr.length / 2);
  const esquerda = await mergeSort(arr.slice(0, meio), setConfronto, setStats);
  const direita = await mergeSort(arr.slice(meio), setConfronto, setStats);

  return await merge(esquerda, direita, setConfronto, setStats);
};

// --- Fim da Lógica do Algoritmo ---


// --- Componente React Principal ---

function App() {
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [confronto, setConfronto] = useState(null); 
  const [rankingFinal, setRankingFinal] = useState([]);
  
  // ATUALIZAÇÃO: stats agora começa com as decisões já feitas
  const [stats, setStats] = useState({ 
    feitos: Object.keys(cacheDeDecisoes).length, // Começa do cache
    total: 0 
  });

  const API_URL = "http://127.0.0.1:8000/api/filmes/para-ranking/";

  // Efeito que roda uma vez para buscar os filmes e iniciar o ranking
  useEffect(() => {
    const iniciarRanking = async () => {
      try {
        setLoading(true);
        const response = await axios.get(API_URL);
        let filmesParaRanquear = response.data;
        
        // Validação: Se não vier filmes (ex: filtro errado)
        if (filmesParaRanquear.length === 0) {
          setError("Nenhum filme encontrado para o ranking (nota 8+ e tipo 'Movie'). Verifique seu CSV e o filtro no crud.py.");
          setLoading(false);
          return;
        }

        // Embaralha a lista inicial
        filmesParaRanquear.sort(() => Math.random() - 0.5);

        setError(null);
        setLoading(false);
        
        // Calcula o n. de comparações (aproximado)
        const n = filmesParaRanquear.length;
        // O(n log n) - Usamos como estimativa TOTAL
        const totalComparacoes = Math.ceil(n * Math.log2(n)); 
        
        setStats(s => ({ ...s, total: totalComparacoes }));

        // --- INICIA O ALGORITMO ---
        const ranking = await mergeSort(filmesParaRanquear, setConfronto, setStats);
        
        // --- RANKING CONCLUÍDO ---
        setRankingFinal(ranking);

      } catch (err) {
        console.error("Erro ao buscar filmes:", err);
        setError("Não foi possível carregar os filmes. O backend está rodando?");
        setLoading(false);
      }
    };

    iniciarRanking();
  }, []); // O array vazio [] significa que isso roda apenas uma vez

  // --- NOVA FUNÇÃO: Botão de Reiniciar ---
  const handleReiniciar = () => {
    if (window.confirm("Tem certeza que quer apagar todo o seu progresso?")) {
      localStorage.removeItem(CACHE_KEY); // Limpa o cache
      window.location.reload(); // Recarrega a página
    }
  };


  // --- Renderização ---

  if (loading) {
    return <h1>Carregando filmes da sua lista...</h1>;
  }

  if (error) {
    return <h1 style={{ color: 'red' }}>{error}</h1>;
  }

  // 1. Se o ranking estiver CONCLUÍDO
  if (rankingFinal.length > 0) {
    return (
      <div className="App">
        <h1>Ranking Final!</h1>
        <button onClick={handleReiniciar} style={{backgroundColor: '#ff4444', color: 'white', padding: '10px', border: 'none', borderRadius: '5px', cursor: 'pointer'}}>
          Reiniciar Ranking
        </button>
        <div className="ranking-final-lista">
          {rankingFinal.map((filme, index) => (
            <div key={filme.id} style={{ display: 'flex', alignItems: 'center', padding: '5px', borderBottom: '1px solid #444' }}>
              <h2 style={{ marginRight: '20px' }}>#{index + 1}</h2>
              <img src={filme.url_poster} alt={filme.title} style={{height: '75px', marginRight: '15px'}} />
              <div>
                <h4>{filme.title} ({filme.year})</h4>
                <p>Sua Nota: {filme.my_rating} | Gêneros: {filme.genres}</p>
              </div>
            </div>
          ))}
        </div>
      </div>
    );
  }

  // 2. Se tiver um CONFRONTO em andamento
  if (confronto) {
    const [filmeA, filmeB] = confronto.filmes;
    
    // Calcula o progresso (pode passar de 100% pois n log n é estimativa)
    const progresso = stats.total > 0 ? ((stats.feitos / stats.total) * 100).toFixed(1) : 0;

    return (
      <div className="App">
        <h1>Qual é o melhor?</h1>
        <p>Progresso: {stats.feitos} / ~{stats.total} (~{progresso}%)</p>
        
        {/* Barra de progresso */}
        <div style={{ width: '90%', backgroundColor: '#555', borderRadius: '5px', margin: '10px 0' }}>
          <div style={{ width: `${Math.min(progresso, 100)}%`, backgroundColor: '#00aaff', height: '20px', borderRadius: '5px' }}></div>
        </div>

        <div className="confronto-area" style={{ display: 'flex', justifyContent: 'center', alignItems: 'flex-start', flexWrap: 'wrap' }}>
          <FilmeCard filme={filmeA} onVoto={() => confronto.resolver(filmeA)} />
          <h2 style={{ alignSelf: 'center', margin: '20px' }}>VS</h2>
          <FilmeCard filme={filmeB} onVoto={() => confronto.resolver(filmeB)} />
        </div>
        
        <button onClick={handleReiniciar} style={{marginTop: '30px', backgroundColor: '#888', padding: '8px', border: 'none', borderRadius: '5px', cursor: 'pointer'}}>
          Reiniciar
        </button>
      </div>
    );
  }

  // 3. Estado inicial (logo após o loading, antes do 1º confronto)
  return <h1>Preparando ranking...</h1>;
}

export default App;
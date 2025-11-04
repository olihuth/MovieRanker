// Em frontend/src/FilmeCard.jsx

import React from 'react';

// Um componente simples para exibir um filme
function FilmeCard({ filme, onVoto }) {
  
  const handleClick = () => {
    onVoto(filme); // Chama a função que foi passada (handleVoto)
  };

  return (
    <div 
      className="filme-card" 
      onClick={handleClick}
      style={{
        border: '2px solid #555',
        borderRadius: '8px',
        margin: '10px',
        padding: '15px',
        width: '300px',
        cursor: 'pointer',
        backgroundColor: '#333',
        transition: 'all 0.2s ease',
      }}
      onMouseEnter={(e) => e.currentTarget.style.borderColor = '#00aaff'}
      onMouseLeave={(e) => e.currentTarget.style.borderColor = '#555'}
    >
      {filme.url_poster ? (
        <img 
          src={filme.url_poster} 
          alt={`Pôster de ${filme.title}`} 
          style={{ width: '100%', height: 'auto', borderRadius: '4px' }} // Adicionei um border-radius
        />
      ) : (
        <div style={{ height: '450px', backgroundColor: '#222', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
          Sem Pôster
        </div>
      )}
      
      <h3 style={{ fontSize: '1.4rem', marginTop: '10px' }}>
        {filme.title} ({filme.year})
      </h3>
      
      {/* Detalhes do filme */}
      <div style={{ textAlign: 'left', fontSize: '0.9rem' }}>
        <p><strong>Sua Nota:</strong> {filme.my_rating}</p>
        
        {/* --- LINHA ADICIONADA --- */}
        {/* Só mostra a linha se 'filme.directors' existir */}
        {filme.directors && (
          <p><strong>Diretor(es):</strong> {filme.directors}</p>
        )}
        {/* ------------------------- */}
        
        <p><strong>Gêneros:</strong> {filme.genres}</p>
      </div>
    </div>
  );
}

export default FilmeCard;
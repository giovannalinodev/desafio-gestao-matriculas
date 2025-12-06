-- Esquema simplificado do desafio (nomes em português)
CREATE TABLE core_aluno (
    id BIGSERIAL PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    email VARCHAR(254) UNIQUE NOT NULL,
    cpf VARCHAR(14) UNIQUE NOT NULL,
    data_ingresso DATE NOT NULL DEFAULT CURRENT_DATE
);

CREATE TABLE core_curso (
    id BIGSERIAL PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    carga_horaria INTEGER NOT NULL,
    valor_inscricao NUMERIC(10,2) NOT NULL,
    status VARCHAR(10) NOT NULL DEFAULT 'ativo'
);

CREATE TABLE core_matricula (
    id BIGSERIAL PRIMARY KEY,
    aluno_id BIGINT NOT NULL REFERENCES core_aluno(id) ON DELETE CASCADE,
    curso_id BIGINT NOT NULL REFERENCES core_curso(id) ON DELETE CASCADE,
    data_matricula DATE NOT NULL DEFAULT CURRENT_DATE,
    status VARCHAR(10) NOT NULL DEFAULT 'pendente',
    UNIQUE(aluno_id, curso_id)
);

-- Exemplo de consulta com JOIN + agregação
-- Total devido e pago por aluno
SELECT a.nome,
       SUM(CASE WHEN m.status = 'pago' THEN c.valor_inscricao ELSE 0 END) AS total_pago,
       SUM(CASE WHEN m.status = 'pendente' THEN c.valor_inscricao ELSE 0 END) AS total_pendente,
       COUNT(m.id) AS matriculas
FROM core_aluno a
LEFT JOIN core_matricula m ON m.aluno_id = a.id
LEFT JOIN core_curso c ON c.id = m.curso_id
GROUP BY a.nome
ORDER BY a.nome;

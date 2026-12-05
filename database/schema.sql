CREATE TABLE IF NOT EXISTS professores (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT NOT NULL UNIQUE,
    senha_hash TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS alunos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    data_nascimento TEXT NOT NULL,
    peso REAL,
    altura REAL,
    telefone TEXT,
    data_cadastro TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS exercicios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    grupo_muscular TEXT,
    descricao TEXT
);

CREATE TABLE IF NOT EXISTS fichas_treino (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    aluno_id INTEGER NOT NULL,
    nome TEXT NOT NULL,
    dia_semana TEXT NOT NULL,
    observacoes TEXT,
    conteudo TEXT,
    FOREIGN KEY (aluno_id) REFERENCES alunos(id),
    UNIQUE (aluno_id, dia_semana)
);

CREATE TABLE IF NOT EXISTS ficha_exercicios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ficha_treino_id INTEGER NOT NULL,
    exercicio_id INTEGER NOT NULL,
    series INTEGER NOT NULL,
    repeticoes TEXT NOT NULL,
    carga REAL,
    descanso INTEGER,
    ordem INTEGER NOT NULL,

    FOREIGN KEY (ficha_treino_id) REFERENCES fichas_treino(id),
    FOREIGN KEY (exercicio_id) REFERENCES exercicios(id)
);
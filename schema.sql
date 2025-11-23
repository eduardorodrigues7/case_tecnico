PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS pet (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    especie TEXT NOT NULL,
    idade INTEGER,
    data_entrada TEXT NOT NULL,  -- formato YYYY-MM-DD
    descricao TEXT
);
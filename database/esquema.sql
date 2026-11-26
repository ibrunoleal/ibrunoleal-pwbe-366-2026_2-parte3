CREATE TABLE IF NOT EXISTS usuarios (
    username TEXT PRIMARY KEY NOT NULL
        CHECK (length(trim(username)) > 0 AND length(username) <= 20),
    password TEXT NOT NULL UNIQUE
        CHECK (length(trim(password)) > 0 AND length(password) <= 300)
);

CREATE TABLE IF NOT EXISTS tarefas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL
        CHECK (length(trim(titulo)) >= 3 AND length(titulo) <= 50),
    conteudo TEXT
        CHECK (length(conteudo) <= 300)
);
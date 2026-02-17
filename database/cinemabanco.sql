CREATE DATABASE cinema;
USE cinema;
CREATE TABLE clientes (
    id_cliente INT AUTO_INCREMENT PRIMARY KEY,
    usuario VARCHAR(100) NOT NULL UNIQUE,
    senha VARCHAR(100) NOT NULL
);
CREATE TABLE filmes (
    id_filme INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(100) NOT NULL 
);
INSERT INTO filmes (titulo) VALUES
('A empregada'),
('Extermínio: O Templo dos Ossos'),
('Avatar 3: Fogo e Cinzas'),
('Tom e Jerry');

CREATE TABLE compras (
    id_compra INT AUTO_INCREMENT PRIMARY KEY,
    id_cliente INT NOT NULL,
    id_filme INT NOT NULL,
    tipo_ingresso VARCHAR(20),
    dia VARCHAR(20),
    pagamento VARCHAR(30),
    data_compra TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente),
    FOREIGN KEY (id_filme) REFERENCES filmes(id_filme)
);

INSERT INTO clientes (usuario, senha)
VALUES ('admin', '123');
UPDATE filmes SET genero = 'suspense' WHERE id_filme = 1;
UPDATE filmes SET genero = 'terror'   WHERE id_filme = 2;
UPDATE filmes SET genero = 'acao'     WHERE id_filme = 3;
UPDATE filmes SET genero = 'animacao' WHERE id_filme = 4;

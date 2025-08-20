DROP DATABASE noticiasdb;
CREATE DATABASE IF NOT EXISTS noticiasdb;
USE noticiasdb;

-- Tablas
CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    es_autorizado BOOLEAN DEFAULT FALSE
);

CREATE TABLE noticias (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(255) NOT NULL,
    contenido TEXT NOT NULL,
    categoria ENUM('Politica', 'Nacional', 'Internacional') NOT NULL,
    fecha_publicacion DATE NOT NULL,
    usuario_id INT,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
);

CREATE TABLE comentarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    noticia_id INT,
    contenido TEXT NOT NULL,
    usuario_id INT,
    FOREIGN KEY (noticia_id) REFERENCES noticias(id),
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
);

-- Usuarios
INSERT INTO usuarios (username, password, es_autorizado) VALUES
('admin1', 'password1', TRUE),
('admin2', 'password2', TRUE),
('user1', 'password3', FALSE),
('user2', 'password4', FALSE),
('jose', 'passwordjose', TRUE),
('nina', 'passwordnina', TRUE),
('marcos', 'passwordmarcos', TRUE);

-- Noticias
INSERT INTO noticias (titulo, contenido, categoria, fecha_publicacion, usuario_id) VALUES
('Elecciones 2025', 'Se anuncian nuevas elecciones presidenciales.', 'Politica', '2025-06-15', 1),
('Nueva ley de educación', 'El parlamento aprueba una reforma educativa.', 'Politica', '2025-06-14', 2),
('Festival nacional de música', 'El festival contará con artistas internacionales.', 'Nacional', '2025-06-13', 3),
('Descubrimiento arqueológico', 'Se hallan restos de una civilización desconocida.', 'Internacional', '2025-06-12', 4),
('Aumento del salario mínimo', 'El gobierno anuncia un aumento del salario.', 'Politica', '2025-06-11', 5),
('Crisis energética mundial', 'Países se reúnen para discutir la crisis energética.', 'Internacional', '2025-06-10', 1),
('Nueva vacuna contra el virus X', 'Se presenta una vacuna experimental prometedora.', 'Internacional', '2025-06-09', 2),
('Premios nacionales de ciencia', 'Se premia a los mejores investigadores del país.', 'Nacional', '2025-06-08', 3),
('Inauguración de autopista', 'Nueva autopista reducirá tiempos de viaje.', 'Nacional', '2025-06-07', 4),
('Acuerdo comercial', 'Dos países firman un acuerdo de libre comercio.', 'Internacional', '2025-06-06', 5);

-- Comentarios (3 por cada noticia)
INSERT INTO comentarios (noticia_id, contenido, usuario_id) VALUES
(1, '¡Excelente noticia!', 3),
(1, 'Espero que sea transparente.', 4),
(1, 'A ver qué pasa este año.', 5),

(2, 'Era necesaria esta reforma.', 3),
(2, 'Buen avance para la educación.', 4),
(2, 'Esperemos resultados positivos.', 5),

(3, 'Me encanta la música nacional.', 3),
(3, '¿Dónde puedo comprar entradas?', 4),
(3, 'Espero ver mi banda favorita.', 5),

(4, '¡Increíble hallazgo!', 3),
(4, 'Esto cambiará la historia.', 4),
(4, 'Quiero saber más detalles.', 5),

(5, 'Por fin suben el salario.', 3),
(5, 'Ojalá no suban los precios también.', 4),
(5, 'Buena medida del gobierno.', 5),

(6, 'Es preocupante esta crisis.', 3),
(6, 'Espero soluciones rápidas.', 4),
(6, 'Afectará la economía mundial.', 5),

(7, 'Gran avance médico.', 3),
(7, 'Espero que sea efectiva.', 4),
(7, '¿Cuándo estará disponible?', 5),

(8, 'Felicidades a los científicos.', 3),
(8, 'Merecido reconocimiento.', 4),
(8, 'Importante para el país.', 5),

(9, 'Mejorará la movilidad.', 3),
(9, '¿Cuándo estará lista?', 4),
(9, 'Espero menos tráfico.', 5),

(10, 'Buen acuerdo para la economía.', 3),
(10, 'Interesante alianza.', 4),
(10, 'Beneficioso para ambos países.', 5);


select * from usuarios;
select * from noticias;
select * from comentarios;

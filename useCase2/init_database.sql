-- Script SQL pour créer la base de données
CREATE DATABASE transport_meteo;
\c transport_meteo

-- Création des tables
CREATE TABLE meteo (
 date DATE PRIMARY KEY,
 temperature FLOAT,
 pluie BOOLEAN,
 vent FLOAT,
 description TEXT
);
CREATE TABLE trafic_bus (
 id SERIAL PRIMARY KEY,
 ligne VARCHAR(10),
 arret VARCHAR(50),
 date DATE,
 nombre_passagers INT,
 FOREIGN KEY (date) REFERENCES meteo(date)
);

-- Insertion de données météo simulées
INSERT INTO meteo VALUES
('2025-03-20', 18.5, false, 10, 'ensoleillé'),
('2025-03-21', 16.2, true, 25, 'pluie'),
('2025-03-22', 17.0, false, 15, 'nuageux');

-- Insertion de données de trafic
INSERT INTO trafic_bus (ligne, arret, date, nombre_passagers) VALUES
('1', 'Place Centrale', '2025-03-20', 320),
('1', 'Place Centrale', '2025-03-21', 210),
('1', 'Place Centrale', '2025-03-22', 280),
('2', 'Gare Sud', '2025-03-20', 150),
('2', 'Gare Sud', '2025-03-21', 90),
('2', 'Gare Sud', '2025-03-22', 120);


# Gestionnaire de tâches avec Docker Compose

## 1. Présentation

Ce projet consiste à déployer une application web de gestion
des tâches avec une base de données PostgreSQL.

L'application est développée avec Python Flask.
Docker Compose permet de gérer les différents services.

## 2. Technologies utilisées

- Ubuntu 22.04
- Docker Engine
- Docker Compose
- Python Flask
- PostgreSQL
- HTML / CSS

## 3. Architecture

Le projet comprend deux conteneurs :

- web : application Flask
- db : base de données PostgreSQL

Un volume Docker nommé postgres_data assure
la persistance des données.

## 4. Installation

Installer Docker Engine et Docker Compose.

Cloner le dépôt :

git clone URL_DU_DEPOT

Accéder au dossier :

cd gestion-taches

Créer le fichier .env à partir de .env.example :

cp .env.example .env

Modifier les paramètres selon les besoins.

## 5. Démarrage

Construire et lancer les services :

sudo docker compose up -d --build

Vérifier les conteneurs :

sudo docker compose ps

## 6. Accès

Ouvrir dans un navigateur :

http://localhost:5000

## 7. Gestion des services

Arrêter les services :

sudo docker compose down

Redémarrer :

sudo docker compose up -d

Consulter les journaux :

sudo docker compose logs

## 8. Persistance

Les données PostgreSQL sont stockées dans
le volume nommé postgres_data.

Le volume est conservé après docker compose down.

Ne pas utiliser docker compose down -v
si les données doivent être conservées.

## 9. Fonctionnalités

- Ajouter une tâche
- Afficher les tâches
- Modifier une tâche
- Supprimer une tâche
- Marquer une tâche comme terminée
- Conserver les données après redémarrage

# Déploiement d'une application web avec base de données (Docker Compose)

## Description

Application web Flask (liste de tâches avec interface : ajout, validation et suppression de tâches) connectée à une base MySQL, conteneurisées avec Docker Compose. Les données sont conservées grâce à un volume Docker persistant.

## Technologies

Docker Compose, Flask (Python), MySQL 8.

## Architecture

| Service | Image                           | Rôle                                                               |
| ------- | ------------------------------- | ------------------------------------------------------------------ |
| `web`   | construite avec le `Dockerfile` | Application Flask (gunicorn), port 5000                            |
| `db`    | `mysql:8.0`                     | Base de données MySQL, données stockées dans le volume `mysqldata` |

## Structure du projet

```
todo-compose/
├── app.py
├── templates/
│   └── index.html
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .env
└── README.md
```

## Prérequis

- Docker Desktop (Docker Compose v2)

## Installation

1. Télécharger et décompresser le projet.
2. Vérifier le fichier `.env` (base de données, utilisateur, mots de passe).

## Variables d'environnement

Le fichier `.env` contient la configuration. Docker Compose le lit automatiquement.

| Variable              | Rôle                                  |
| --------------------- | ------------------------------------- |
| `MYSQL_DATABASE`      | Nom de la base de données             |
| `MYSQL_USER`          | Utilisateur utilisé par l'application |
| `MYSQL_PASSWORD`      | Mot de passe de cet utilisateur       |
| `MYSQL_ROOT_PASSWORD` | Mot de passe administrateur MySQL     |

## Lancement

```bash
docker compose up -d --build
docker compose ps
```

Patienter environ 30 secondes au premier lancement, le temps que MySQL démarre.

## Accès à l'application

- Application (interface web) : `http://localhost:5000`
- API liste des tâches (JSON) : `http://localhost:5000/api/tasks`

## Test de persistance des données

1. Ouvrir `http://localhost:5000` et ajouter quelques tâches (en cocher une).
2. Supprimer les conteneurs (sans supprimer le volume) :
   `docker compose down`
3. Vérifier que le volume `mysqldata` existe toujours :
   `docker volume ls`
4. Relancer les conteneurs :
   `docker compose up -d`
5. Attendre environ 30 secondes, puis recharger `http://localhost:5000` : les tâches sont toujours présentes.

Vérification optionnelle directement dans MySQL :
`docker compose exec db mysql -uroot -prootpass123 todos -e "SELECT * FROM tasks;"`

## Arrêt

- `docker compose down` : arrête et supprime les conteneurs, les données sont conservées.
- `docker compose down -v` : supprime aussi le volume, les données sont perdues.

## Dépannage

- Port 5000 occupé : remplacer `"5000:5000"` par `"5001:5000"` dans `docker-compose.yml`, puis utiliser `http://localhost:5001`.
- Voir les journaux d'erreurs : `docker compose logs`.
- Erreur `Access denied for user` après un changement de mot de passe dans `.env` : exécuter une seule fois `docker compose down -v`, puis relancer.

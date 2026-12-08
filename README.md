# lab_05 - Application Python conteneurisée

Petite application Python 3 qui interroge un service d'API public
([Official Joke API](https://official-joke-api.appspot.com/random_joke))
et affiche une blague.

## Contenu du repository

- `app.py` : le programme, qui utilise la librairie `requests`
- `requirements.txt` : les dépendances du programme
- `Dockerfile` : définit l'image du conteneur, qui exécute `app.py`
- `.github/workflows/docker.yml` : pipeline GitHub Actions (build, scan Trivy, publication)

## Exécution locale

    pip install -r requirements.txt
    python app.py

## Exécution avec Docker

    docker build -t my-python-app .
    docker run --rm my-python-app

## Pipeline CI/CD

À chaque push sur la branche `main`, GitHub Actions :

1. construit l'image Docker
2. la scanne avec Trivy (vulnérabilités HIGH et CRITICAL)
3. la publie sur le registre GitHub Packages (ghcr.io)

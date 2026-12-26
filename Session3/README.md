# Séance 3 : wrappers et FastAPI

- `Session3_Wrappers_FastAPI_TP1.pdf` : les slides. D'abord les paquets « wrappers » qui appellent une API à votre place, puis FastAPI : construire sa propre petite API, comprendre les endpoints et les méthodes (GET, POST, PUT, DELETE), et ranger un projet en dossiers.
- `FastAPI_demos/` : le code vu en cours.
  - `live_coding/` : l'API construite pas à pas, en cinq fichiers. Chacun ajoute quelque chose au précédent.
  - `1_single_file/` : l'API complète dans un seul fichier, avec `client.py` qui l'appelle.
  - `2_organised/` : la même API rangée en dossiers (routers, services, schemas, utils).

Pour essayer une démo, installez les paquets (`pip install fastapi uvicorn requests`), placez-vous dans le dossier qui contient `main.py` et lancez `python -m uvicorn main:app --reload`. Pour `2_organised`, c'est le dossier qui contient `app/`, et la commande est `python -m uvicorn app.main:app --reload`. Puis ouvrez http://127.0.0.1:8000/docs dans le navigateur.

Le travail pratique de la séance est dans le dossier `TP_FastAPI`.

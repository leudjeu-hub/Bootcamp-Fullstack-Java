# ☕ Bootcamp Fullstack Java – 16 semaines

Cours **interactif et autonome** pour devenir développeur Fullstack Java en 16 semaines.
Un bloc de semaines, un outil, un livrable.

👉 **Suivre le cours en ligne : https://leudjeu-hub.github.io/Bootcamp-Fullstack-Java/**

🌍 Disponible en **français**, **English** et **Deutsch** (sélecteur FR / EN / DE en haut de la page).

🐍 **Nouveau : parcours Fullstack Python** (Python · FastAPI · PostgreSQL · React), accessible via le **menu déroulant** en haut de la page
ou directement : **https://leudjeu-hub.github.io/Bootcamp-Fullstack-Java/#py**

## Le programme

| Semaines | Module | Contenu | Livrable |
|---|---|---|---|
| 1 – 2 | Les bases de l'informatique | Fonctionnement d'un serveur, terminal, Git, Java, programmation orientée objet | Programme Java en ligne de commande sur GitHub |
| 3 – 4 | Les bases de données | Modèle relationnel, SQL (CRUD), MySQL, jointures, agrégats | Scripts `schema.sql`, `data.sql`, `requetes.sql` |
| 5 – 8 | Les frameworks : Spring | Spring Boot, API REST, Spring Data JPA, validation, tests, Spring Security + JWT | API REST connectée à MySQL |
| 9 – 12 | Le front-end | HTML, CSS (Flexbox, Grid, responsive), React, appels à l'API, React Router | Application React connectée à l'API |
| 13 – 16 | L'automatisation | CI/CD, GitHub Actions, secrets, Docker, déploiement, portfolio | Pipeline CI verte + application en ligne |

## Le parcours Python

Même durée, même projet LibraStock et même front React : seule la partie serveur change.

| Semaines | Module | Contenu | Livrable |
|---|---|---|---|
| 1 – 2 | Les bases de l'informatique | Serveur, terminal, Git, Python (types, listes, dictionnaires, fonctions), objets, exceptions, venv/pip, modules | Programme Python en ligne de commande sur GitHub |
| 3 – 4 | Les bases de données | Modèle relationnel, SQL (CRUD), PostgreSQL, jointures, agrégats, requêtes depuis Python (psycopg) | Scripts SQL + `rapport.py` |
| 5 – 8 | Le framework : FastAPI | FastAPI, Pydantic, API REST, SQLAlchemy 2, Alembic, pytest, JWT + rôles | API REST connectée à PostgreSQL |
| 9 – 12 | Le front-end | HTML, CSS, React, appels à l'API, React Router (identique au parcours Java) | Application React connectée à l'API |
| 13 – 16 | L'automatisation | GitHub Actions (ruff, pytest, PostgreSQL en CI), secrets, Docker, Docker Compose, déploiement, portfolio | Pipeline CI verte + application en ligne |

**Stack :** Python 3.12 · FastAPI · Pydantic · SQLAlchemy · Alembic · PostgreSQL · pytest · React (Vite) · GitHub Actions · Docker

Pourquoi FastAPI plutôt que Django ? Le projet est une API REST consommée par un front React séparé : c'est exactement le cas
d'usage de FastAPI, et le contrat d'API reste identique à celui du parcours Java.

## Le projet fil rouge : LibraStock

Une application de gestion de stock pour une librairie-papeterie : produits, catégories,
entrées et sorties de stock, alertes de réapprovisionnement, rôles `VENDEUR` / `ADMIN`.

**Stack :** Java 21 · Spring Boot · Spring Data JPA · MySQL · React (Vite) · GitHub Actions · Docker

## Fonctionnalités du cours

- 2 parcours (Java et Python), chacun 5 modules et 18 leçons, plus de 240 slides au total
- Menu déroulant pour changer de parcours, progression enregistrée séparément pour chaque parcours
- Quiz avec correction et explication
- Exercices avec solution cachée (« Voir une solution »)
- Progression enregistrée dans le navigateur
- Navigation au clavier (← →), adapté au mobile
- 3 langues : français, anglais, allemand (le code des exemples reste identique)
- Un seul fichier `index.html`, sans dépendance

## Utiliser le cours en local

```bash
git clone https://github.com/leudjeu-hub/Bootcamp-Fullstack-Java.git
cd Bootcamp-Fullstack-Java
open index.html   # ou double-clic sur le fichier
```

## Modifier le contenu

Le contenu français est dans `source/content.py`, les traductions dans `source/content_en.py` et `source/content_de.py`,
les textes de l'interface dans `source/ui.py`. Le parcours Python est dans `source/content_py.py` (+ `content_py_en.py`, `content_py_de.py`) :
les leçons communes (serveur, Git, SQL, front-end, CI/CD) sont reprises du parcours Java avec `REUSE(...)` et adaptées automatiquement.
Le tout est injecté dans `source/template.html` :

```bash
cd source
python3 build.py   # régénère ../index.html
```

## Licence

Contenu sous licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr) : libre de partager et d'adapter en citant l'auteur.

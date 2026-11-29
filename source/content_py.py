# -*- coding: utf-8 -*-
# Contenu du cours "Bootcamp Fullstack Python en 16 semaines"
# Même projet fil rouge (LibraStock), même front React que le parcours Java.
# Les leçons indépendantes de la stack serveur sont reprises du parcours Java
# avec REUSE(...) ; build.py les copie (dans chaque langue) et applique les adaptations.
from content import T, C, Q, E, OBJ


def REUSE(module_id, lesson_index, code=None, code_sub=None):
    """Reprend une leçon du parcours Java.
    code     : {indice_slide: nouveau_code} remplace le code d'une slide de type code
    code_sub : [(ancien, nouveau)] remplacements dans le code de toutes les slides de code
    Les adaptations de texte (par langue) sont dans SUBS des fichiers content_py*.py."""
    return {"reuse": [module_id, lesson_index], "code": code or {}, "code_sub": code_sub or []}


PROJECT = """
<p>Tout au long du bootcamp, tu construis <b>une seule application</b>, de bout en bout :
<b>LibraStock</b>, une application de gestion de stock pour une librairie-papeterie.</p>
<ul>
<li><b>Produits</b> : livres, cahiers, stylos… avec prix, quantité en stock et catégorie.</li>
<li><b>Mouvements de stock</b> : entrées (livraison fournisseur) et sorties (vente).</li>
<li><b>Alertes</b> : liste des produits sous le seuil minimum.</li>
<li><b>Utilisateurs</b> : rôle <code>VENDEUR</code> et rôle <code>ADMIN</code>.</li>
</ul>
<p>Chaque module ajoute une brique : la base PostgreSQL, puis l'API Python/FastAPI, puis l'interface React,
puis la pipeline automatique. À la fin, tu as un vrai projet à montrer dans ton portfolio.</p>
<p><small>C'est le même projet que dans le parcours Java : seule la partie serveur change. Tu peux donc comparer les deux approches.</small></p>
"""

# Adaptations du texte des leçons reprises du parcours Java (FR)
SUBS = [
    ("qui appelle l'API <b>Spring Boot</b> (serveur), qui lit et écrit dans <b>MySQL</b>",
     "qui appelle l'API <b>FastAPI</b> (serveur), qui lit et écrit dans <b>PostgreSQL</b>"),
    ("3306 = MySQL, 8080 = souvent Spring Boot en local", "5432 = PostgreSQL, 8000 = souvent FastAPI en local"),
    ("Exécuter le code Java", "Exécuter le code Python"),
    ("Côté Spring, autorise l'origine du front (CORS) : <code>@CrossOrigin(\"http://localhost:5173\")</code> ou une configuration globale.",
     "Côté FastAPI, autorise l'origine du front (CORS) avec <code>CORSMiddleware</code> : <code>app.add_middleware(CORSMiddleware, allow_origins=[\"http://localhost:5173\"], allow_methods=[\"*\"], allow_headers=[\"*\"])</code>."),
    ("(MySQL, PostgreSQL…)", "(PostgreSQL, MySQL, SQLite…)"),
]

GITIGNORE = """
# Ne jamais versionner :
.venv/           # environnement virtuel Python
__pycache__/     # fichiers compilés Python
*.pyc
.pytest_cache/
node_modules/    # dépendances JavaScript
.env             # mots de passe et secrets !
.idea/
.vscode/
.DS_Store
"""

CREATE_TABLES_PG = """
-- Dans psql : CREATE DATABASE librastock;  puis  \\c librastock

CREATE TABLE categorie (
    id  INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nom VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE produit (
    id            INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nom           VARCHAR(150) NOT NULL,
    prix          NUMERIC(10,2) NOT NULL,
    stock         INT NOT NULL DEFAULT 0,
    seuil_minimum INT NOT NULL DEFAULT 5,
    categorie_id  INT REFERENCES categorie(id)
);
"""

MODULES = [
# ---------------------------------------------------------------- MODULE 1
{
"id": "m1", "weeks": "Semaines 1 & 2", "title": "Les bases de l'informatique",
"icon": "🖥️", "color": "#7CFC00",
"summary": "Comprendre ce qui se passe derrière une application web : le serveur, Git et le langage Python.",
"deliverable": "Un dépôt GitHub public contenant un petit programme Python en ligne de commande (gestion d'une liste de produits en mémoire), avec un environnement virtuel, un <code>requirements.txt</code> et au moins 5 commits propres.",
"lessons": [
REUSE("m1", 0),
REUSE("m1", 1, code={5: GITIGNORE}, code_sub=[("git add Main.java            # préparer un fichier (ou: git add .)",
                                                "git add main.py              # préparer un fichier (ou: git add .)")]),
{
"title": "C'est quoi Python ?",
"slides": [
OBJ(["Comprendre ce qu'est un langage interprété", "Installer Python et choisir un éditeur", "Écrire variables, conditions, boucles, listes et fonctions"]),
T("Python en une slide", """
<p><b>Python</b> est un langage <b>interprété</b>, au typage <b>dynamique</b>, réputé pour sa lisibilité. Il est très utilisé pour le web (FastAPI, Django), la data, l'IA et l'automatisation.</p>
<div class="flow"><span>📄 main.py<br><small>code source</small></span><span class="arrow">python3 →</span><span>🐍 Interpréteur<br><small>lit et exécute ligne par ligne</small></span></div>
<ul>
<li><b>Pas de compilation</b> séparée : <code>python3 main.py</code> exécute directement le fichier.</li>
<li>Les <b>blocs</b> sont délimités par l'<b>indentation</b> (4 espaces), pas par des accolades.</li>
<li>Installe <b>Python 3.12</b> ou plus récent depuis <a href="https://www.python.org/downloads/" target="_blank" rel="noopener">python.org</a> (sur Mac aussi possible avec Homebrew).</li>
<li><b>Éditeur</b> conseillé : VS Code + extension Python, ou PyCharm Community (gratuit).</li>
</ul>
<p><b>Comparé à Java</b> : moins de code à écrire et un démarrage plus rapide, mais les erreurs de type apparaissent à l'exécution. Les <b>annotations de type</b> (<code>prix: float</code>) et les outils de vérification compensent en partie : FastAPI s'en sert énormément.</p>
"""),
C("Variables et types", "python", """
nom = "Cahier A4"          # str : texte
stock = 140                # int : nombre entier
prix = 2.50                # float : nombre décimal
disponible = stock > 0     # bool : True / False

print(f"{nom} coûte {prix:.2f} €")       # f-string : texte avec variables
print("Disponible :", disponible)
print(type(prix))                         # <class 'float'>

# Annotations de type : facultatives pour Python, mais très utiles (éditeur, FastAPI)
seuil_minimum: int = 20
"""),
C("Conditions et boucles", "python", """
stock = 8
seuil_minimum = 10

if stock == 0:
    print("Rupture de stock !")
elif stock < seuil_minimum:
    print("Stock faible, commander bientôt.")
else:
    print("Stock OK")

for jour in range(1, 4):              # 1, 2, 3
    print(f"Inventaire du jour {jour}")

while stock > 0:
    stock -= 3
print("Stock final :", stock)
""", "Attention à l'<b>indentation</b> : c'est elle qui indique ce qui est « dans » le <code>if</code> ou la boucle. Un décalage oublié = un bug ou une <code>IndentationError</code>."),
C("Listes et dictionnaires", "python", """
# Liste : une suite ordonnée
produits = ["Cahier A4", "Stylo bleu", "Le Petit Prince"]
produits.append("Gomme")
print(len(produits), produits[0])     # 4 Cahier A4

# Dictionnaire : des paires clé → valeur (comme un objet JSON)
cahier = {"nom": "Cahier A4", "prix": 2.50, "stock": 140}
cahier["stock"] -= 10
print(cahier["nom"], cahier["stock"])

# Liste de dictionnaires + compréhension de liste
catalogue = [
    {"nom": "Cahier A4", "stock": 140, "seuil": 20},
    {"nom": "Stylo bleu", "stock": 6, "seuil": 30},
]
alertes = [p["nom"] for p in catalogue if p["stock"] < p["seuil"]]
print(alertes)                        # ['Stylo bleu']
"""),
C("Fonctions", "python", """
def valeur_stock(prix: float, quantite: int) -> float:
    \"\"\"Renvoie la valeur d'un stock (prix x quantité).\"\"\"
    return prix * quantite


def est_en_alerte(stock: int, seuil: int = 10) -> bool:   # seuil a une valeur par défaut
    return stock < seuil


print(valeur_stock(2.50, 140))        # 350.0
print(est_en_alerte(8))               # True
print(est_en_alerte(8, seuil=5))      # False (argument nommé)
""", "Les annotations <code>-> float</code> ne sont pas vérifiées par Python à l'exécution, mais ton éditeur et des outils comme <b>mypy</b> les utilisent pour détecter les erreurs."),
Q("Comment Python sait-il quelles lignes font partie d'un bloc if ?", ["Grâce aux accolades { }", "Grâce à l'indentation", "Grâce au mot-clé end", "Grâce aux points-virgules"], 1, "En Python, l'<b>indentation</b> fait partie de la syntaxe. Par convention : 4 espaces par niveau."),
Q("Quel type de donnée est {\"nom\": \"Cahier\", \"stock\": 140} ?", ["Une liste", "Un tuple", "Un dictionnaire", "Une chaîne de caractères"], 2, "Un <b>dictionnaire</b> (<code>dict</code>) associe des clés à des valeurs. C'est la structure la plus proche d'un objet JSON."),
E("Exercice : fonctions de stock", """
<ol><li>Crée un fichier <code>stock.py</code> avec une liste de 5 produits (dictionnaires avec <code>nom</code>, <code>prix</code>, <code>stock</code>, <code>seuil</code>).</li>
<li>Écris une fonction <code>valeur_totale(produits)</code> qui renvoie la valeur totale du stock.</li>
<li>Écris une fonction <code>produits_en_alerte(produits)</code> qui renvoie la liste des noms sous le seuil.</li>
<li>Affiche les deux résultats avec <code>python3 stock.py</code>.</li></ol>
""", """
produits = [
    {"nom": "Cahier A4", "prix": 2.50, "stock": 140, "seuil": 20},
    {"nom": "Stylo bleu", "prix": 0.80, "stock": 6, "seuil": 30},
    {"nom": "Le Petit Prince", "prix": 7.90, "stock": 12, "seuil": 5},
    {"nom": "Gomme", "prix": 0.50, "stock": 3, "seuil": 20},
    {"nom": "Règle 30 cm", "prix": 1.20, "stock": 40, "seuil": 10},
]


def valeur_totale(produits: list[dict]) -> float:
    return sum(p["prix"] * p["stock"] for p in produits)


def produits_en_alerte(produits: list[dict]) -> list[str]:
    return [p["nom"] for p in produits if p["stock"] < p["seuil"]]


print(f"Valeur du stock : {valeur_totale(produits):.2f} €")
print("En alerte :", ", ".join(produits_en_alerte(produits)))
""", "python"),
]},
{
"title": "Python : objets, modules et environnements",
"slides": [
OBJ(["Créer des classes et des objets", "Gérer les erreurs avec les exceptions", "Isoler un projet avec un environnement virtuel (venv) et pip", "Organiser le code en modules"]),
T("Les objets en Python", """
<p>Une <b>classe</b> est un plan, un <b>objet</b> est une instance construite à partir de ce plan.
Dans LibraStock, <code>Produit</code> est une classe ; « Cahier A4 » est un objet.</p>
<ul>
<li><code>__init__</code> est le <b>constructeur</b> : il initialise les attributs.</li>
<li><code>self</code> désigne l'objet courant (l'équivalent de <code>this</code> en Java), toujours en premier paramètre des méthodes.</li>
<li>Pas de <code>private</code> en Python : par <b>convention</b>, un attribut qui commence par <code>_</code> est interne et ne doit pas être modifié de l'extérieur.</li>
</ul>
<p>Les <b>règles métier</b> (ne jamais vendre plus que le stock) vont dans les méthodes : c'est l'<b>encapsulation</b>.</p>
"""),
C("Une classe Produit", "python", """
class StockInsuffisant(Exception):
    \"\"\"Erreur métier : on essaie de vendre plus que le stock.\"\"\"


class Produit:
    def __init__(self, nom: str, prix: float, stock: int = 0, seuil_minimum: int = 5):
        if prix <= 0:
            raise ValueError("Le prix doit être positif")
        self.nom = nom
        self.prix = prix
        self.stock = stock
        self.seuil_minimum = seuil_minimum

    def vendre(self, quantite: int) -> None:
        if quantite > self.stock:
            raise StockInsuffisant(f"{self.nom} : {self.stock} en stock")
        self.stock -= quantite

    def est_en_alerte(self) -> bool:
        return self.stock < self.seuil_minimum

    def __repr__(self) -> str:          # affichage lisible avec print()
        return f"Produit({self.nom!r}, stock={self.stock})"


cahier = Produit("Cahier A4", 2.50, stock=140, seuil_minimum=20)
try:
    cahier.vendre(200)
except StockInsuffisant as e:
    print("Vente refusée :", e)
"""),
C("dataclass et Enum : moins de code", "python", """
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum


class TypeMouvement(Enum):
    ENTREE = "ENTREE"
    SORTIE = "SORTIE"


@dataclass                      # génère __init__, __repr__ et __eq__ automatiquement
class Mouvement:
    produit: str
    type: TypeMouvement
    quantite: int
    date: datetime = field(default_factory=datetime.now)


m = Mouvement("Cahier A4", TypeMouvement.SORTIE, 3)
print(m)        # Mouvement(produit='Cahier A4', type=<TypeMouvement.SORTIE: 'SORTIE'>, ...)
""", "Tu retrouveras cette idée (des classes décrites par des champs typés) avec <b>Pydantic</b> et <b>SQLAlchemy</b> dans le module 3."),
C("Environnement virtuel et pip", "bash", """
cd librastock
python3 -m venv .venv            # crée un environnement isolé pour ce projet
source .venv/bin/activate        # l'activer (Windows : .venv\\Scripts\\activate)
python --version                 # c'est maintenant le Python du projet

pip install rich                 # installer une bibliothèque (ici : affichage en couleur)
pip freeze > requirements.txt    # noter les dépendances et leurs versions
deactivate                       # quitter l'environnement

# Sur un autre ordinateur (ou dans la CI) :
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
""", "Règle d'or : <b>un projet = un environnement virtuel</b>. On ne versionne jamais <code>.venv/</code>, seulement <code>requirements.txt</code>."),
C("Organiser le code en modules", "text", """
librastock/
├── .venv/                 # ignoré par Git
├── requirements.txt
├── README.md
└── librastock/
    ├── __init__.py        # fait du dossier un package
    ├── modeles.py         # classes Produit, Mouvement, exceptions
    ├── inventaire.py      # fonctions : ajouter, vendre, alertes…
    └── main.py            # point d'entrée (menu en ligne de commande)

# Dans main.py :
#   from librastock.modeles import Produit, StockInsuffisant
# Lancer depuis la racine du projet :
#   python -m librastock.main
""", "Un fichier <code>.py</code> = un <b>module</b>. Un dossier avec <code>__init__.py</code> = un <b>package</b>."),
Q("À quoi sert un environnement virtuel (venv) ?", ["À accélérer Python", "À isoler les dépendances d'un projet des autres projets", "À héberger le projet sur GitHub", "À compiler le code"], 1, "Chaque projet a ses propres bibliothèques et versions, sans conflit avec les autres projets ni avec le Python du système."),
Q("Que représente self dans une méthode ?", ["La classe elle-même", "L'objet sur lequel la méthode est appelée", "Le module courant", "Le premier argument passé par l'utilisateur"], 1, "Dans <code>cahier.vendre(3)</code>, Python appelle <code>Produit.vendre(cahier, 3)</code> : <code>self</code> vaut <code>cahier</code>."),
E("🎯 Livrable du module 1", """
<p>Crée un programme en ligne de commande <b>LibraStock v0</b> :</p>
<ul><li>une classe <code>Produit</code> avec les règles de vente (exception <code>StockInsuffisant</code>) ;</li>
<li>un menu : 1. lister · 2. ajouter · 3. vendre · 4. alertes · 0. quitter ;</li>
<li>les données en mémoire (une liste de produits) ;</li>
<li>un environnement virtuel, un <code>requirements.txt</code> et un <code>.gitignore</code> ;</li>
<li>le code sur GitHub avec au moins 5 commits clairs et un README.</li></ul>
""", """
from librastock.modeles import Produit, StockInsuffisant

produits: list[Produit] = [Produit("Cahier A4", 2.50, 140, 20), Produit("Stylo bleu", 0.80, 6, 30)]


def main() -> None:
    while True:
        choix = input("\\n1. Lister  2. Ajouter  3. Vendre  4. Alertes  0. Quitter > ")
        if choix == "1":
            for i, p in enumerate(produits):
                print(f"{i}. {p.nom:<20} {p.prix:>6.2f} €  stock {p.stock}")
        elif choix == "2":
            nom = input("Nom : ")
            prix = float(input("Prix : "))
            stock = int(input("Stock : "))
            produits.append(Produit(nom, prix, stock))
        elif choix == "3":
            i, qte = int(input("N° du produit : ")), int(input("Quantité : "))
            try:
                produits[i].vendre(qte)
                print("Vente enregistrée ✓")
            except (StockInsuffisant, IndexError) as e:
                print("Erreur :", e)
        elif choix == "4":
            for p in produits:
                if p.est_en_alerte():
                    print(f"⚠️  {p.nom} : {p.stock} (seuil {p.seuil_minimum})")
        elif choix == "0":
            break


if __name__ == "__main__":
    main()
""", "python"),
]},
]},

# ---------------------------------------------------------------- MODULE 2
{
"id": "m2", "weeks": "Semaines 3 & 4", "title": "Les bases de données",
"icon": "🗄️", "color": "#00D1FF",
"summary": "Stocker les données de façon durable avec SQL et PostgreSQL, puis les interroger depuis Python.",
"deliverable": "Un script <code>schema.sql</code> et un script <code>data.sql</code> qui créent et remplissent la base LibraStock (catégories, produits, mouvements), un fichier <code>requetes.sql</code> avec 10 requêtes utiles et un script Python <code>rapport.py</code> qui affiche les alertes.",
"lessons": [
REUSE("m2", 0),
REUSE("m2", 1, code={1: CREATE_TABLES_PG}),
{
"title": "PostgreSQL en pratique : jointures, agrégats et Python",
"slides": [
OBJ(["Installer et lancer PostgreSQL", "Combiner des tables avec JOIN", "Calculer avec COUNT, SUM, GROUP BY", "Interroger la base depuis Python", "Livrer les scripts du module 2"]),
C("Lancer PostgreSQL (avec Docker, recommandé)", "bash", """
docker run --name pg-librastock \\
  -e POSTGRES_PASSWORD=secret \\
  -e POSTGRES_DB=librastock \\
  -p 5432:5432 -d postgres:16

# Se connecter avec le client en ligne de commande psql
docker exec -it pg-librastock psql -U postgres -d librastock

# Dans psql :
#   \\dt            lister les tables
#   \\d produit     décrire la table produit
#   \\i schema.sql  exécuter un fichier SQL
#   \\q             quitter
""", "Sans Docker : installe PostgreSQL depuis postgresql.org (ou <b>Postgres.app</b> sur Mac). Pour explorer la base en mode graphique : <b>pgAdmin</b> ou <b>DBeaver</b> (gratuits)."),
C("JOIN : combiner plusieurs tables", "sql", """
-- Nom du produit + nom de sa catégorie
SELECT p.nom AS produit, c.nom AS categorie, p.stock
FROM produit p
JOIN categorie c ON p.categorie_id = c.id;

-- LEFT JOIN : garde aussi les catégories sans produit
SELECT c.nom, p.nom
FROM categorie c
LEFT JOIN produit p ON p.categorie_id = c.id;
"""),
C("Agrégats : compter et additionner", "sql", """
-- Nombre de produits et valeur du stock par catégorie
SELECT c.nom                 AS categorie,
       COUNT(p.id)           AS nb_produits,
       SUM(p.prix * p.stock) AS valeur_stock
FROM categorie c
JOIN produit p ON p.categorie_id = c.id
GROUP BY c.nom
HAVING SUM(p.prix * p.stock) > 50
ORDER BY valeur_stock DESC;
""", "<code>WHERE</code> filtre les lignes <i>avant</i> le regroupement, <code>HAVING</code> filtre les groupes <i>après</i>. Avec PostgreSQL, on répète l'expression dans <code>HAVING</code> (l'alias n'y est pas accepté)."),
C("Interroger PostgreSQL depuis Python", "python", """
# pip install "psycopg[binary]"
import psycopg

URL = "postgresql://postgres:secret@localhost:5432/librastock"

with psycopg.connect(URL) as conn:
    with conn.cursor() as cur:
        cur.execute(
            "SELECT nom, stock, seuil_minimum FROM produit WHERE stock < %s ORDER BY stock",
            (10,),                      # paramètres séparés de la requête
        )
        for nom, stock, seuil in cur.fetchall():
            print(f"⚠️  {nom} : {stock} (seuil {seuil})")
""", "Ne construis <b>jamais</b> une requête en collant du texte (<code>f\"... WHERE nom = '{nom}'\"</code>) : c'est la porte ouverte à l'<b>injection SQL</b>. Passe toujours les valeurs en paramètres (<code>%s</code>)."),
Q("Quelle clause regroupe les lignes pour calculer un total par catégorie ?", ["ORDER BY", "GROUP BY", "LIMIT", "JOIN"], 1, "<code>GROUP BY</code> crée un groupe par valeur ; <code>SUM</code>, <code>COUNT</code>, <code>AVG</code> calculent sur chaque groupe."),
Q("Pourquoi passer les valeurs avec %s au lieu de les insérer dans le texte SQL ?", ["C'est plus rapide à écrire", "Pour éviter l'injection SQL", "Parce que PostgreSQL n'accepte pas les f-strings", "Pour trier les résultats"], 1, "Le pilote envoie la requête et les valeurs séparément : une valeur malveillante ne peut pas modifier la requête."),
E("🎯 Livrable du module 2", """
<p>Dans ton dépôt, crée un dossier <code>database/</code> avec :</p>
<ul><li><code>schema.sql</code> : les 4 tables (categorie, produit, mouvement_stock, utilisateur) ;</li>
<li><code>data.sql</code> : au moins 3 catégories, 15 produits et 20 mouvements ;</li>
<li><code>requetes.sql</code> : 10 requêtes commentées (alertes, chiffre d'affaires par mois, top 5 des ventes…) ;</li>
<li><code>rapport.py</code> : un script Python qui affiche les produits en alerte et la valeur du stock par catégorie.</li></ul>
""", """
CREATE TABLE mouvement_stock (
    id             INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    produit_id     INT NOT NULL REFERENCES produit(id),
    type           VARCHAR(10) NOT NULL CHECK (type IN ('ENTREE', 'SORTIE')),
    quantite       INT NOT NULL CHECK (quantite > 0),
    date_mouvement TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- Chiffre d'affaires par mois
SELECT date_trunc('month', m.date_mouvement) AS mois,
       SUM(m.quantite * p.prix)              AS chiffre_affaires
FROM mouvement_stock m
JOIN produit p ON p.id = m.produit_id
WHERE m.type = 'SORTIE'
GROUP BY mois
ORDER BY mois;
""", "sql"),
]},
]},

# ---------------------------------------------------------------- MODULE 3
{
"id": "m3", "weeks": "Semaines 5 à 8", "title": "Le framework : FastAPI",
"icon": "⚡", "color": "#05998B",
"summary": "Construire une API REST professionnelle avec FastAPI, Pydantic, SQLAlchemy et PostgreSQL, testée et sécurisée.",
"deliverable": "Une API FastAPI fonctionnelle (CRUD produits, mouvements de stock, alertes) connectée à PostgreSQL, avec validation, migrations Alembic, gestion des erreurs, tests pytest et authentification JWT.",
"lessons": [
{
"title": "Introduction à FastAPI",
"slides": [
OBJ(["Comprendre le rôle d'un framework web", "Savoir pourquoi on choisit FastAPI", "Créer et lancer un projet", "Utiliser la documentation automatique /docs"]),
T("Framework : pourquoi FastAPI ?", """
<p>Un <b>framework web</b> s'occupe de la « plomberie » (recevoir les requêtes HTTP, lire le JSON, renvoyer les réponses) pour que tu écrives seulement la logique de ton application.</p>
<table class="tbl">
<tr><th>Framework</th><th>Points forts</th><th>Quand le choisir</th></tr>
<tr><td><b>FastAPI</b></td><td>Moderne, rapide, validation automatique avec les annotations de type, documentation générée</td><td>API REST + front séparé (notre cas)</td></tr>
<tr><td><b>Django</b></td><td>« Tout compris » : ORM, admin, authentification, templates</td><td>Site complet rendu côté serveur, back-office</td></tr>
<tr><td><b>Flask</b></td><td>Minimaliste et simple</td><td>Petits services, prototypes</td></tr>
</table>
<p>FastAPI s'appuie sur deux briques : <b>Pydantic</b> (validation des données) et <b>Starlette</b> (serveur web asynchrone). L'application est exécutée par un serveur <b>ASGI</b> : <b>Uvicorn</b>.</p>
<p><small>Honnêtement : Django est aussi très demandé sur le marché. Une fois FastAPI maîtrisé, les concepts (routes, ORM, migrations) se transfèrent facilement.</small></p>
"""),
C("Créer le projet", "bash", """
mkdir librastock-api && cd librastock-api
python3 -m venv .venv && source .venv/bin/activate
pip install "fastapi[standard]" sqlalchemy "psycopg[binary]" alembic pyjwt "pwdlib[argon2]"
pip freeze > requirements.txt

# Structure visée
# librastock-api/
# ├── app/
# │   ├── __init__.py
# │   ├── main.py          # création de l'application
# │   ├── database.py      # connexion PostgreSQL
# │   ├── models.py        # tables (SQLAlchemy)
# │   ├── schemas.py       # données JSON (Pydantic)
# │   ├── securite.py      # JWT, mots de passe
# │   └── routers/         # une route par ressource
# ├── migrations/          # Alembic
# ├── tests/
# └── requirements.txt
"""),
C("app/main.py : Hello FastAPI", "python", """
from fastapi import FastAPI

app = FastAPI(title="LibraStock API", version="0.1.0")


@app.get("/hello")
def hello():
    return {"message": "Bonjour LibraStock 👋"}     # dict → JSON automatiquement


@app.get("/hello/{nom}")
def hello_nom(nom: str, majuscules: bool = False):  # paramètre de chemin + paramètre de requête
    texte = f"Bonjour {nom}"
    return {"message": texte.upper() if majuscules else texte}
"""),
C("Lancer le serveur", "bash", """
fastapi dev app/main.py          # mode développement : redémarre à chaque modification
# équivalent : uvicorn app.main:app --reload

curl http://127.0.0.1:8000/hello
curl "http://127.0.0.1:8000/hello/Alain?majuscules=true"
# Ouvre http://127.0.0.1:8000/docs : documentation interactive (Swagger UI)
""", "La page <b>/docs</b> est générée à partir de ton code et de tes annotations de type : tu peux y tester chaque route directement, sans Postman."),
T("Les dépendances avec Depends", """
<p>FastAPI a son propre système d'<b>injection de dépendances</b> : une fonction déclare ce dont elle a besoin, FastAPI le fournit.</p>
<ul>
<li>une <b>session de base de données</b> ouverte puis fermée à chaque requête ;</li>
<li>l'<b>utilisateur connecté</b>, lu dans le token JWT ;</li>
<li>une <b>vérification de rôle</b> (seul un <code>ADMIN</code> peut supprimer).</li>
</ul>
<pre><code>def lister(db: Session = Depends(get_db)): ...</code></pre>
<p>Tu verras ces trois cas dans les leçons suivantes. Avantage : en test, on peut <b>remplacer</b> une dépendance (par ex. une base de test) sans toucher aux routes.</p>
"""),
Q("Qu'est-ce que la page /docs d'une application FastAPI ?", ["Un fichier README", "Une documentation interactive générée automatiquement à partir du code", "La documentation officielle de Python", "Un outil de débogage de la base"], 1, "FastAPI génère une spécification <b>OpenAPI</b> à partir des routes et des types, et l'affiche avec Swagger UI."),
E("Exercice : ta première route", """
<ol><li>Crée le projet et le fichier <code>app/main.py</code>.</li>
<li>Ajoute une route <code>GET /api/statut</code> qui renvoie <code>{"statut": "ok", "version": "0.1.0"}</code>.</li>
<li>Ajoute une route <code>GET /api/tva/{prix}</code> qui renvoie le prix TTC avec une TVA de 20 % par défaut, modifiable avec un paramètre <code>?taux=5.5</code>.</li>
<li>Teste les deux routes dans <code>/docs</code>, puis commit et push.</li></ol>
""", """
@app.get("/api/statut")
def statut():
    return {"statut": "ok", "version": app.version}


@app.get("/api/tva/{prix}")
def prix_ttc(prix: float, taux: float = 20.0):
    return {"ht": prix, "taux": taux, "ttc": round(prix * (1 + taux / 100), 2)}
""", "python"),
]},
{
"title": "Construire une API REST avec Pydantic",
"slides": [
OBJ(["Concevoir des routes REST", "Valider les données avec Pydantic", "Renvoyer les bons codes HTTP", "Organiser les routes avec APIRouter"]),
T("Les routes de LibraStock", """
<table class="tbl">
<tr><th>Méthode</th><th>URL</th><th>Action</th><th>Code</th></tr>
<tr><td>GET</td><td>/api/produits</td><td>Lister</td><td>200</td></tr>
<tr><td>GET</td><td>/api/produits/{id}</td><td>Détail</td><td>200 / 404</td></tr>
<tr><td>POST</td><td>/api/produits</td><td>Créer</td><td>201</td></tr>
<tr><td>PUT</td><td>/api/produits/{id}</td><td>Modifier</td><td>200</td></tr>
<tr><td>DELETE</td><td>/api/produits/{id}</td><td>Supprimer</td><td>204</td></tr>
<tr><td>GET</td><td>/api/produits/alertes</td><td>Stock faible</td><td>200</td></tr>
<tr><td>POST</td><td>/api/stock/sortie</td><td>Vente</td><td>200 / 409</td></tr>
</table>
<p>Les URL désignent des <b>ressources</b> (noms au pluriel), la méthode HTTP indique l'<b>action</b>. C'est exactement le même contrat que l'API Spring du parcours Java : le front React fonctionne avec les deux.</p>
"""),
C("app/schemas.py : les données JSON", "python", """
from pydantic import BaseModel, ConfigDict, Field
from pydantic.alias_generators import to_camel


class Schema(BaseModel):
    # Python en snake_case, JSON en camelCase : seuil_minimum <-> "seuilMinimum"
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True,
                              from_attributes=True)


class ProduitCreate(Schema):
    nom: str = Field(min_length=1, max_length=150)
    prix: float = Field(gt=0)
    stock: int = Field(default=0, ge=0)
    seuil_minimum: int = Field(default=5, ge=0)
    categorie_id: int | None = None


class ProduitOut(ProduitCreate):
    id: int
""", "Si une donnée ne respecte pas le schéma (nom vide, prix négatif…), FastAPI répond automatiquement <b>422</b> avec le détail des erreurs. Tu n'écris aucun <code>if</code> de validation."),
C("app/routers/produits.py : un CRUD (en mémoire pour commencer)", "python", """
from fastapi import APIRouter, HTTPException, status

from app.schemas import ProduitCreate, ProduitOut

router = APIRouter(prefix="/api/produits", tags=["produits"])

produits: dict[int, ProduitOut] = {}     # provisoire : remplacé par PostgreSQL à la leçon suivante
prochain_id = 1


@router.get("", response_model=list[ProduitOut])
def lister():
    return list(produits.values())


@router.get("/alertes", response_model=list[ProduitOut])   # avant /{produit_id} !
def alertes():
    return [p for p in produits.values() if p.stock < p.seuil_minimum]


@router.get("/{produit_id}", response_model=ProduitOut)
def detail(produit_id: int):
    if produit_id not in produits:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Produit introuvable")
    return produits[produit_id]


@router.post("", response_model=ProduitOut, status_code=status.HTTP_201_CREATED)
def creer(donnees: ProduitCreate):
    global prochain_id
    produit = ProduitOut(id=prochain_id, **donnees.model_dump())
    produits[prochain_id] = produit
    prochain_id += 1
    return produit


@router.delete("/{produit_id}", status_code=status.HTTP_204_NO_CONTENT)
def supprimer(produit_id: int):
    if produits.pop(produit_id, None) is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Produit introuvable")
""", "L'<b>ordre</b> des routes compte : <code>/alertes</code> doit être déclarée avant <code>/{produit_id}</code>, sinon FastAPI essaie de lire « alertes » comme un identifiant."),
C("Brancher le routeur et tester", "bash", r"""
# Dans app/main.py :
#   from app.routers import produits
#   app.include_router(produits.router)

curl -X POST http://localhost:8000/api/produits \
  -H "Content-Type: application/json" \
  -d '{"nom": "Cahier A4", "prix": 2.5, "stock": 140, "seuilMinimum": 20}'

curl http://localhost:8000/api/produits
curl -i http://localhost:8000/api/produits/999                  # 404
curl -i -X POST http://localhost:8000/api/produits \
  -H "Content-Type: application/json" -d '{"nom": "", "prix": -3}'   # 422
"""),
Q("Quel code HTTP renvoyer après la création réussie d'un produit ?", ["200 OK", "201 Created", "204 No Content", "302 Found"], 1, "<b>201 Created</b> indique qu'une nouvelle ressource a été créée. On le précise avec <code>status_code=201</code>."),
Q("Que se passe-t-il si le client envoie {\"nom\": \"Stylo\", \"prix\": -3} ?", ["Le produit est créé avec un prix négatif", "FastAPI renvoie 422 sans exécuter la fonction", "Le serveur plante avec une erreur 500", "Le prix est remplacé par 0"], 1, "Pydantic valide les données <i>avant</i> l'appel de ta fonction. <code>Field(gt=0)</code> refuse un prix négatif → <b>422 Unprocessable Entity</b>."),
E("Exercice : modifier un produit", """
<ol><li>Ajoute la route <code>PUT /api/produits/{produit_id}</code> qui remplace un produit existant.</li>
<li>Elle renvoie 404 si le produit n'existe pas.</li>
<li>Teste-la dans <code>/docs</code> : création, modification, puis lecture.</li></ol>
""", """
@router.put("/{produit_id}", response_model=ProduitOut)
def modifier(produit_id: int, donnees: ProduitCreate):
    if produit_id not in produits:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Produit introuvable")
    produits[produit_id] = ProduitOut(id=produit_id, **donnees.model_dump())
    return produits[produit_id]
""", "python"),
]},
{
"title": "SQLAlchemy et PostgreSQL",
"slides": [
OBJ(["Comprendre le rôle d'un ORM", "Configurer la connexion à PostgreSQL", "Décrire les tables avec SQLAlchemy", "Faire évoluer le schéma avec Alembic"]),
T("ORM : des objets Python au lieu du SQL", """
<p>Un <b>ORM</b> (<i>Object-Relational Mapping</i>) fait le lien entre les <b>classes Python</b> et les <b>tables SQL</b> :</p>
<div class="flow"><span>🐍 classe Produit</span><span class="arrow">⇄ SQLAlchemy ⇄</span><span>🗄️ table produit</span></div>
<ul>
<li><b>SQLAlchemy</b> : l'ORM de référence en Python (version 2).</li>
<li><b>psycopg</b> : le pilote qui parle à PostgreSQL.</li>
<li><b>Alembic</b> : les <b>migrations</b>, c'est-à-dire l'historique versionné des changements de schéma (comme Git, mais pour la base).</li>
</ul>
<p>Attention à ne pas confondre : les <b>modèles SQLAlchemy</b> (<code>models.py</code>) décrivent les tables, les <b>schémas Pydantic</b> (<code>schemas.py</code>) décrivent le JSON échangé avec le client.</p>
"""),
C("app/database.py : la connexion", "python", """
import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Jamais de mot de passe dans le code : variable d'environnement (fichier .env en local)
DATABASE_URL = os.environ.get(
    "DATABASE_URL", "postgresql+psycopg://postgres:secret@localhost:5432/librastock"
)

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()          # une session par requête HTTP…
    try:
        yield db
    finally:
        db.close()               # …toujours fermée, même en cas d'erreur
"""),
C("app/models.py : les tables", "python", """
from datetime import datetime
from decimal import Decimal

from sqlalchemy import ForeignKey, Numeric, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Categorie(Base):
    __tablename__ = "categorie"
    id: Mapped[int] = mapped_column(primary_key=True)
    nom: Mapped[str] = mapped_column(String(100), unique=True)
    produits: Mapped[list["Produit"]] = relationship(back_populates="categorie")


class Produit(Base):
    __tablename__ = "produit"
    id: Mapped[int] = mapped_column(primary_key=True)
    nom: Mapped[str] = mapped_column(String(150))
    prix: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    stock: Mapped[int] = mapped_column(default=0)
    seuil_minimum: Mapped[int] = mapped_column(default=5)
    categorie_id: Mapped[int | None] = mapped_column(ForeignKey("categorie.id"))
    categorie: Mapped["Categorie | None"] = relationship(back_populates="produits")


class MouvementStock(Base):
    __tablename__ = "mouvement_stock"
    id: Mapped[int] = mapped_column(primary_key=True)
    produit_id: Mapped[int] = mapped_column(ForeignKey("produit.id"))
    type: Mapped[str] = mapped_column(String(10))          # "ENTREE" ou "SORTIE"
    quantite: Mapped[int]
    date_mouvement: Mapped[datetime] = mapped_column(server_default=func.now())
""", "<code>Mapped[int | None]</code> rend la colonne facultative (NULL autorisé). Le prix est un <code>Decimal</code> en base (pas d'erreur d'arrondi) ; le schéma Pydantic le convertit en nombre JSON."),
C("Les routes avec la base de données", "python", """
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Produit
from app.schemas import ProduitCreate, ProduitOut

router = APIRouter(prefix="/api/produits", tags=["produits"])
DB = Annotated[Session, Depends(get_db)]      # raccourci réutilisable


@router.get("", response_model=list[ProduitOut])
def lister(db: DB, recherche: str | None = None):
    requete = select(Produit).order_by(Produit.nom)
    if recherche:
        requete = requete.where(Produit.nom.ilike(f"%{recherche}%"))
    return db.scalars(requete).all()


@router.get("/{produit_id}", response_model=ProduitOut)
def detail(produit_id: int, db: DB):
    produit = db.get(Produit, produit_id)
    if produit is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Produit introuvable")
    return produit


@router.post("", response_model=ProduitOut, status_code=status.HTTP_201_CREATED)
def creer(donnees: ProduitCreate, db: DB):
    produit = Produit(**donnees.model_dump())
    db.add(produit)
    db.commit()           # écrit réellement en base
    db.refresh(produit)   # récupère l'id généré
    return produit
""", "<code>ilike</code> = recherche sans tenir compte des majuscules. SQLAlchemy génère une requête paramétrée : pas d'injection SQL possible ici."),
C("Migrations avec Alembic", "bash", """
alembic init migrations

# Dans migrations/env.py :
#   from app.database import DATABASE_URL
#   from app.models import Base
#   config.set_main_option("sqlalchemy.url", DATABASE_URL)
#   target_metadata = Base.metadata

alembic revision --autogenerate -m "tables initiales"   # compare les modèles et la base
alembic upgrade head                                    # applique les migrations
alembic history                                         # voir l'historique
""", "Relis toujours le fichier de migration généré avant de l'appliquer : l'autogénération ne détecte pas tout (renommage de colonne, par exemple)."),
Q("Que fait db.commit() ?", ["Il envoie le code sur GitHub", "Il valide la transaction : les changements sont réellement enregistrés en base", "Il ferme la connexion", "Il crée les tables"], 1, "Tant qu'on n'a pas fait <code>commit()</code>, les changements restent dans la transaction et peuvent être annulés (<code>rollback()</code>)."),
Q("Quel est le rôle d'Alembic ?", ["Valider le JSON", "Versionner et appliquer les changements du schéma de la base", "Servir l'application", "Hacher les mots de passe"], 1, "Chaque migration est un fichier versionné dans Git : toute l'équipe (et la CI) peut reconstruire exactement le même schéma."),
E("Exercice : les alertes depuis la base", """
<ol><li>Ajoute la route <code>GET /api/produits/alertes</code> qui renvoie les produits dont le stock est inférieur au seuil, du plus faible au plus élevé.</li>
<li>Attention à l'ordre de déclaration des routes.</li>
<li>Vérifie le résultat dans <code>/docs</code> avec les données de ton script <code>data.sql</code>.</li></ol>
""", """
# À placer AVANT la route /{produit_id}
@router.get("/alertes", response_model=list[ProduitOut])
def alertes(db: DB):
    requete = (
        select(Produit)
        .where(Produit.stock < Produit.seuil_minimum)
        .order_by(Produit.stock)
    )
    return db.scalars(requete).all()
""", "python"),
]},
{
"title": "Qualité : erreurs, tests et sécurité",
"slides": [
OBJ(["Isoler la logique métier dans un service", "Renvoyer des erreurs JSON propres", "Écrire des tests avec pytest", "Comprendre l'authentification par JWT et les rôles", "Livrer l'API du module 3"]),
C("app/services/stock.py : la logique métier", "python", """
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models import MouvementStock, Produit


class StockInsuffisant(Exception):
    pass


def vendre(db: Session, produit_id: int, quantite: int) -> Produit:
    produit = db.get(Produit, produit_id)
    if produit is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Produit introuvable")
    if produit.stock < quantite:
        raise StockInsuffisant(produit.nom)
    produit.stock -= quantite
    db.add(MouvementStock(produit_id=produit.id, type="SORTIE", quantite=quantite))
    db.commit()           # tout ou rien : stock ET mouvement dans la même transaction
    db.refresh(produit)
    return produit
"""),
C("La route de vente et l'erreur 409", "python", """
# app/schemas.py
class MouvementIn(Schema):
    produit_id: int                 # en JSON : "produitId"
    quantite: int = Field(gt=0)

# app/routers/stock.py
from app.services.stock import vendre

router = APIRouter(prefix="/api/stock", tags=["stock"])

@router.post("/sortie", response_model=ProduitOut)
def sortie(mouvement: MouvementIn, db: DB):
    return vendre(db, mouvement.produit_id, mouvement.quantite)

# app/main.py : transformer l'erreur métier en réponse HTTP
from fastapi import Request
from fastapi.responses import JSONResponse
from app.services.stock import StockInsuffisant

@app.exception_handler(StockInsuffisant)
def stock_insuffisant(request: Request, exc: StockInsuffisant):
    return JSONResponse(status_code=409, content={"erreur": f"Stock insuffisant : {exc}"})
""", "Le service ne connaît pas HTTP pour l'erreur métier : c'est le gestionnaire d'exception qui choisit le code <b>409 Conflict</b>. Le front React du module 4 attend justement ce 409."),
C("tests/test_api.py : tests avec pytest", "python", """
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app

# Base SQLite en mémoire : rapide et vide à chaque test
engine = create_engine("sqlite://", connect_args={"check_same_thread": False},
                       poolclass=StaticPool)
TestSession = sessionmaker(bind=engine)


def get_test_db():
    db = TestSession()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture
def client():
    Base.metadata.create_all(engine)
    app.dependency_overrides[get_db] = get_test_db     # on remplace la vraie base
    yield TestClient(app)
    app.dependency_overrides.clear()
    Base.metadata.drop_all(engine)


def test_produit_inexistant_renvoie_404(client):
    assert client.get("/api/produits/9999").status_code == 404


def test_creation_sans_nom_renvoie_422(client):
    assert client.post("/api/produits", json={"prix": 2.5}).status_code == 422


def test_vente_superieure_au_stock_ne_change_rien(client):
    p = client.post("/api/produits", json={"nom": "Stylo", "prix": 0.8, "stock": 2}).json()
    r = client.post("/api/stock/sortie", json={"produitId": p["id"], "quantite": 5})
    assert r.status_code == 409
    assert client.get(f"/api/produits/{p['id']}").json()["stock"] == 2
""", "Lance les tests avec <code>pytest -v</code> (installe <code>pytest</code> et <code>httpx</code>). Quand tu ajoutes la sécurité, définis la variable <code>JWT_SECRET</code> et remplace aussi la dépendance <code>utilisateur_courant</code> dans la fixture. Pour tester des requêtes propres à PostgreSQL, utilise une vraie base PostgreSQL : c'est ce que fera la CI en semaine 13."),
T("Sécurité : JWT et rôles", """
<ol class="steps">
<li>L'utilisateur envoie email + mot de passe à <code>POST /api/auth/login</code>.</li>
<li>Le serveur vérifie le mot de passe (stocké <b>haché</b> avec Argon2, jamais en clair).</li>
<li>Il renvoie un <b>token JWT</b> signé, qui contient l'identifiant, le rôle et une date d'expiration.</li>
<li>Le client envoie ce token dans chaque requête : <code>Authorization: Bearer &lt;token&gt;</code>.</li>
<li>Une <b>dépendance FastAPI</b> vérifie le token et les droits : un <code>VENDEUR</code> peut vendre, seul un <code>ADMIN</code> peut supprimer un produit.</li>
</ol>
<p>Bibliothèques : <b>PyJWT</b> pour les tokens, <b>pwdlib</b> (Argon2) pour les mots de passe.</p>
"""),
C("app/securite.py : tokens et rôles", "python", """
import os
from datetime import datetime, timedelta, timezone
from typing import Annotated

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from pwdlib import PasswordHash

SECRET = os.environ["JWT_SECRET"]            # jamais dans le code !
hacheur = PasswordHash.recommended()          # Argon2
oauth2 = OAuth2PasswordBearer(tokenUrl="/api/auth/login")


def creer_token(email: str, role: str) -> str:
    expire = datetime.now(timezone.utc) + timedelta(hours=8)
    return jwt.encode({"sub": email, "role": role, "exp": expire}, SECRET, algorithm="HS256")


def utilisateur_courant(token: Annotated[str, Depends(oauth2)]) -> dict:
    try:
        return jwt.decode(token, SECRET, algorithms=["HS256"])
    except jwt.InvalidTokenError:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Token invalide ou expiré")


def exiger_admin(user: Annotated[dict, Depends(utilisateur_courant)]) -> dict:
    if user["role"] != "ADMIN":
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Réservé aux administrateurs")
    return user
"""),
C("Protéger les routes", "python", """
# Toutes les routes produits exigent un utilisateur connecté
router = APIRouter(prefix="/api/produits", tags=["produits"],
                   dependencies=[Depends(utilisateur_courant)])

@router.delete("/{produit_id}", status_code=204, dependencies=[Depends(exiger_admin)])
def supprimer(produit_id: int, db: DB): ...


# app/routers/auth.py
@router.post("/api/auth/login")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], db: DB):
    user = db.scalar(select(Utilisateur).where(Utilisateur.email == form.username))
    if user is None or not hacheur.verify(form.password, user.mot_de_passe_hash):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Identifiants incorrects")
    return {"access_token": creer_token(user.email, user.role), "token_type": "bearer"}
""", "Le formulaire OAuth2 attend <code>username</code> et <code>password</code> (format formulaire) : c'est ce qui active le bouton <b>Authorize</b> de <code>/docs</code>. Au moment de l'inscription : <code>hacheur.hash(mot_de_passe)</code>."),
Q("Comment doit-on stocker les mots de passe ?", ["En clair dans la base", "Chiffrés avec une clé écrite dans le code", "Hachés avec un algorithme comme Argon2 ou bcrypt", "Dans le token JWT"], 2, "Un hachage est irréversible : même en cas de fuite de la base, les mots de passe ne sont pas lisibles directement."),
E("🎯 Livrable du module 3", """
<p>Une API FastAPI <code>librastock-api</code> avec :</p>
<ul><li>CRUD complet pour <b>produits</b> et <b>catégories</b> ;</li>
<li><code>POST /api/stock/entree</code> et <code>POST /api/stock/sortie</code> (avec mouvement enregistré) ;</li>
<li><code>GET /api/produits/alertes</code> ;</li>
<li>validation Pydantic + erreurs JSON propres (404, 409, 422) ;</li>
<li>migrations Alembic ;</li>
<li>au moins 8 tests pytest qui passent ;</li>
<li>login JWT avec rôles VENDEUR / ADMIN ;</li>
<li>un README qui explique comment lancer le projet.</li></ul>
""", """
Checklist d'auto-évaluation :
[ ] pytest → tous les tests passent
[ ] alembic upgrade head crée la base à partir de zéro
[ ] Toutes les routes testées dans /docs (bouton Authorize)
[ ] Aucun mot de passe ni secret dans le code (variables d'environnement, .env ignoré par Git)
[ ] Un VENDEUR reçoit 403 sur DELETE /api/produits/{id}
[ ] Vendre plus que le stock renvoie 409 et ne modifie rien
""", "text"),
]},
]},

# ---------------------------------------------------------------- MODULE 4
{
"id": "m4", "weeks": "Semaines 9 à 12", "title": "Le front-end",
"icon": "🎨", "color": "#61DAFB",
"summary": "Créer l'interface de LibraStock avec HTML, CSS et React, connectée à ton API FastAPI.",
"deliverable": "Une application React LibraStock : connexion, liste des produits avec recherche, formulaire d'ajout, enregistrement d'une vente et tableau de bord des alertes, connectée à ton API FastAPI.",
"lessons": [
REUSE("m4", 0),
REUSE("m4", 1),
REUSE("m4", 2),
REUSE("m4", 3, code_sub=[("// ex. http://localhost:8080", "// ex. http://localhost:8000")]),
]},

# ---------------------------------------------------------------- MODULE 5
{
"id": "m5", "weeks": "Semaines 13 à 16", "title": "L'automatisation",
"icon": "⚙️", "color": "#2088FF",
"summary": "Automatiser les tests, la qualité du code et le déploiement avec GitHub Actions, puis livrer le projet final.",
"deliverable": "Une pipeline GitHub Actions qui vérifie (ruff), teste (pytest) et construit l'API et le front à chaque push, une application déployée en ligne et un dépôt portfolio soigné (README, captures, schéma d'architecture).",
"lessons": [
REUSE("m5", 0),
{
"title": "Pipeline pour Python et React",
"slides": [
OBJ(["Vérifier et tester l'API Python automatiquement", "Utiliser une base PostgreSQL dans la CI", "Construire le front React automatiquement", "Gérer les secrets"]),
C(".github/workflows/ci.yml", "yaml", """
name: CI LibraStock

on:
  push:
    branches: [main]
  pull_request:

jobs:
  api:
    runs-on: ubuntu-latest
    services:
      postgres:
        image: postgres:16
        env:
          POSTGRES_PASSWORD: test
          POSTGRES_DB: librastock
        ports: ["5432:5432"]
        options: >-
          --health-cmd pg_isready --health-interval 10s
          --health-timeout 5s --health-retries 5
    defaults:
      run:
        working-directory: api
    env:
      DATABASE_URL: postgresql+psycopg://postgres:test@localhost:5432/librastock
      JWT_SECRET: secret-de-test-ci
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: pip
          cache-dependency-path: api/requirements*.txt
      - run: pip install -r requirements.txt -r requirements-dev.txt
      - name: Qualité du code
        run: ruff check .
      - name: Migrations
        run: alembic upgrade head
      - name: Tests
        run: pytest -v

  web:
    runs-on: ubuntu-latest
    defaults:
      run:
        working-directory: web
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 20
          cache: npm
          cache-dependency-path: web/package-lock.json
      - run: npm ci
      - run: npm run build
"""),
C("api/pyproject.toml : configurer les outils", "toml", """
# Outils de développement (fichier api/requirements-dev.txt) :
#   pytest
#   httpx
#   ruff

[tool.ruff]
line-length = 100

[tool.ruff.lint]
select = ["E", "F", "I", "B"]   # erreurs de style, bugs, ordre des imports

[tool.pytest.ini_options]
testpaths = ["tests"]
""", "<b>Ruff</b> est un linter très rapide : il signale les variables inutilisées, les imports en trop, les bugs probables. <code>ruff format</code> formate aussi le code automatiquement."),
T("Les secrets", """
<p>Un mot de passe, une clé de signature JWT ou un token de déploiement ne doivent <b>jamais</b> être écrits dans le code.</p>
<ol class="steps">
<li>En local : un fichier <code>.env</code> (dans le <code>.gitignore</code>) et un <code>.env.example</code> versionné, sans les vraies valeurs.</li>
<li>Sur GitHub : <b>Settings → Secrets and variables → Actions → New repository secret</b>.</li>
<li>Utilise-le dans un workflow : <code>${{ secrets.JWT_SECRET }}</code>. GitHub le masque dans les logs.</li>
</ol>
<p>Dans la CI ci-dessus, les valeurs sont volontairement factices (base de test jetable). Les vrais secrets servent à l'étape de <b>déploiement</b>.</p>
<p>Bonus : active la <b>protection de la branche main</b> pour interdire un merge tant que la CI n'est pas verte.</p>
"""),
Q("Pourquoi la CI démarre-t-elle un service PostgreSQL ?", ["Pour stocker les logs de GitHub", "Pour exécuter les migrations et les tests contre la même base qu'en production", "Pour héberger le site", "Parce que pytest l'exige"], 1, "Les tests contre SQLite sont rapides, mais seule une vraie base PostgreSQL garantit que les migrations et les requêtes spécifiques fonctionnent."),
Q("Comment utiliser un secret nommé DEPLOY_TOKEN dans un workflow ?", ["$DEPLOY_TOKEN", "${{ secrets.DEPLOY_TOKEN }}", "{{ DEPLOY_TOKEN }}", "os.environ[\"DEPLOY_TOKEN\"]"], 1, "La syntaxe des expressions GitHub Actions est <code>${{ ... }}</code>, et les secrets sont dans le contexte <code>secrets</code>."),
E("Exercice : casse la CI exprès", """
<ol><li>Ajoute le workflow <code>ci.yml</code> à ton projet et pousse sur main : vérifie que tout est vert dans l'onglet <b>Actions</b>.</li>
<li>Crée une branche, ajoute un import inutilisé et modifie un test pour qu'il échoue, puis ouvre une <i>pull request</i>.</li>
<li>Observe le ❌ rouge : quelle étape échoue en premier, ruff ou pytest ? Lis les logs.</li>
<li>Corrige (<code>ruff check --fix .</code> aide), pousse à nouveau, constate le ✅.</li></ol>
""", """
Ce que tu dois retenir :
- Chaque push sur la PR relance la CI automatiquement.
- L'étape "Qualité du code" échoue d'abord : les étapes suivantes ne sont pas exécutées.
- Les logs de pytest indiquent le nom du test, la ligne et la valeur attendue / obtenue.
- Avec la protection de branche, le bouton "Merge" reste bloqué tant que la CI est rouge.
"""),
]},
{
"title": "Déploiement et projet final",
"slides": [
OBJ(["Conteneuriser l'API avec Docker", "Lancer toute l'application avec Docker Compose", "Déployer en ligne", "Préparer ton portfolio et ton CV", "Livrer le projet final"]),
C("Dockerfile de l'API", "dockerfile", """
FROM python:3.12-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1

# Les dépendances d'abord : cette couche reste en cache tant que requirements.txt ne change pas
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
EXPOSE 8000
# Applique les migrations puis démarre le serveur (PORT est fourni par certains hébergeurs)
CMD ["sh", "-c", "alembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
"""),
C("docker-compose.yml : tout lancer en une commande", "yaml", """
services:
  db:
    image: postgres:16
    environment:
      POSTGRES_PASSWORD: ${DB_PASSWORD}
      POSTGRES_DB: librastock
    volumes: [db-data:/var/lib/postgresql/data]
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 5s
      retries: 10
  api:
    build: ./api
    environment:
      DATABASE_URL: postgresql+psycopg://postgres:${DB_PASSWORD}@db:5432/librastock
      JWT_SECRET: ${JWT_SECRET}
    ports: ["8000:8000"]
    depends_on:
      db:
        condition: service_healthy     # attendre que PostgreSQL soit prêt
volumes:
  db-data:
""", "<code>docker compose up -d</code> démarre la base et l'API (les valeurs viennent du fichier <code>.env</code>). Le front React construit (<code>npm run build</code>) peut être servi par <b>Nginx</b> ou hébergé sur un service statique."),
T("Où déployer ?", """
<table class="tbl">
<tr><th>Partie</th><th>Options simples pour débuter</th></tr>
<tr><td>Front React</td><td>GitHub Pages, Netlify, Vercel</td></tr>
<tr><td>API FastAPI</td><td>Render, Railway, Fly.io (avec ou sans Docker), ou un petit serveur VPS avec Nginx</td></tr>
<tr><td>PostgreSQL</td><td>Neon, Supabase, ou la base managée de l'hébergeur de l'API</td></tr>
</table>
<p>Les offres gratuites changent souvent (mise en veille après inactivité, limites de stockage) : vérifie les conditions actuelles avant de choisir.
Pense à définir <code>DATABASE_URL</code> et <code>JWT_SECRET</code> dans les variables d'environnement de l'hébergeur, et à autoriser l'URL du front dans la configuration CORS.</p>
"""),
T("Ton portfolio", """
<p>Un recruteur passe environ une minute sur ton dépôt. Rends-la efficace :</p>
<ul>
<li><b>README</b> : une phrase qui explique le projet, une capture d'écran, le lien vers la démo en ligne.</li>
<li><b>Schéma d'architecture</b> : React → API FastAPI → PostgreSQL, avec la pipeline CI/CD.</li>
<li><b>Stack technique</b> et <b>comment lancer le projet</b> en 3 commandes.</li>
<li>Un <b>badge CI</b> vert en haut du README, et le lien vers la page <code>/docs</code> de l'API en ligne.</li>
<li>Sur ton CV : « Développement d'une application fullstack (Python 3.12, FastAPI, SQLAlchemy, PostgreSQL, React, Docker, GitHub Actions) » + lien.</li>
</ul>
"""),
Q("Pourquoi copier requirements.txt et installer les dépendances avant de copier le reste du code ?", ["Pour que l'image soit plus sécurisée", "Pour profiter du cache Docker : les dépendances ne sont réinstallées que si requirements.txt change", "Parce que Python l'exige", "Pour lancer les tests"], 1, "Docker met chaque étape en cache. Si seul ton code change, la couche « pip install » est réutilisée : le build passe de plusieurs minutes à quelques secondes."),
E("🏁 Projet final", """
<p>Ton dépôt <code>librastock</code> contient :</p>
<ul><li><code>api/</code> (FastAPI), <code>web/</code> (React), <code>database/</code> (scripts SQL du module 2) ;</li>
<li><code>docker-compose.yml</code> pour tout lancer en local ;</li>
<li>une pipeline CI verte (ruff + tests + build) et un déploiement en ligne ;</li>
<li>un README de portfolio avec capture, schéma et lien de démo.</li></ul>
<p>Présente ton projet en 3 minutes comme dans un entretien : le problème, ta solution, la stack, une difficulté rencontrée et comment tu l'as résolue.</p>
""", """
Checklist finale :
[ ] git clone + docker compose up → l'application fonctionne
[ ] Badge CI vert dans le README
[ ] Démo en ligne accessible (front + /docs de l'API)
[ ] Aucun secret dans l'historique Git
[ ] Tu sais expliquer chaque couche : React → REST/JSON → FastAPI → Pydantic → SQLAlchemy → PostgreSQL
[ ] Tu sais expliquer la pipeline : push → ruff → tests → build → déploiement
"""),
]},
]},
]

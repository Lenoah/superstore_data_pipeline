# Superstore Data Pipeline

Pipeline ETL complet pour l'analyse de données e-commerce — Examen 2025-2026
**HE2B-ISIB** · Auteur : Noah Mengue Dieudonne Francis · Encadrant : Sylvain HURAUX

---

## Description

Ce projet implémente un pipeline de transformation de données en plusieurs étapes à partir du dataset **Superstore** (9 995 transactions e-commerce). Il démontre l'intégration de multiples technologies de bases de données et de formats de données :

```
superstore.csv
    → PostgreSQL  (modèle relationnel, 12 tables, 3NF)
    → XML         (export hiérarchique + validation DTD/XSD)
    → HTML / JSON (transformations XSLT)
    → RethinkDB   (base NoSQL, 4 collections indexées)
    → Dashboard   (Streamlit + Plotly)
```

---

## Stack technique

| Couche | Technologie |
|--------|-------------|
| Langage | Python 3.10 |
| Base relationnelle | PostgreSQL |
| Base NoSQL | RethinkDB |
| ORM / Connexion | SQLAlchemy, psycopg2 |
| Traitement données | pandas |
| XML / XSLT | lxml |
| Dashboard | Streamlit, Plotly |
| Configuration | python-dotenv |
| Présentation | Jupyter Notebook |

---

## Structure du projet

```
project/
├── main.py                        # Point d'entrée CLI
├── dashboard.py                   # Dashboard Streamlit interactif
├── academic_presentation.ipynb    # Documentation académique complète
│
├── config/
│   └── settings.py                # Chargement des variables d'environnement
│
├── data/
│   └── superstore.csv             # Dataset source (9 995 lignes)
│
├── db/
│   ├── connection.py              # Factory SQLAlchemy
│   ├── create_database.py         # Création de la base PostgreSQL
│   ├── create_tables.py           # Création des tables (DDL)
│   ├── insert_csv.py              # Import CSV → PostgreSQL
│   ├── export_xml.py              # Export PostgreSQL → XML
│   ├── validate_xml.py            # Validation DTD / XSD
│   ├── xsl_to_html.py             # Transformation XSLT → HTML
│   ├── xsl_to_json.py             # Transformation XSLT → JSON
│   └── import_to_rethinkdb.py     # Import JSON → RethinkDB
│
├── sql/
│   └── create_superstore.sql      # Schéma SQL (12 tables, clés étrangères)
│
└── xml/
    ├── superstore.dtd             # Schéma DTD
    ├── superstore.xsd             # Schéma XSD
    ├── xsl_to_html.xsl            # Feuille de style HTML
    └── xsl_to_json.xsl            # Feuille de style JSON
```

---

## Installation

### Prérequis

- Python 3.10+
- PostgreSQL (en cours d'exécution sur `localhost:5432`)
- RethinkDB (en cours d'exécution sur `localhost:28015`)

### Dépendances Python

```bash
pip install sqlalchemy psycopg2-binary pandas lxml streamlit plotly python-dotenv rethinkdb
```

### Configuration

Créer le fichier `config/.env` à partir du modèle suivant :

```env
POSTGRES_USER=postgres
POSTGRES_PASSWORD=votre_mot_de_passe
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_DB=examen_2027_db

RETHINKDB_HOST=localhost
RETHINKDB_PORT=28015
```

---

## Utilisation

### Pipeline complet

```bash
python main.py --all
```

### Étapes individuelles

```bash
python main.py --create-db           # Créer la base PostgreSQL
python main.py --import-csv          # Importer le CSV dans PostgreSQL
python main.py --export-xml          # Exporter PostgreSQL → XML
python main.py --validate-xml        # Valider le XML (DTD)
python main.py --validate-xsd        # Valider le XML (XSD)
python main.py --generate-html       # Générer le rapport HTML via XSLT
python main.py --generate-json       # Générer le JSON via XSLT
python main.py --import-to-rethinkdb # Importer dans RethinkDB
```

### Dashboard interactif

```bash
streamlit run dashboard.py
```

Le dashboard propose :
- KPIs : chiffre d'affaires, profit, marge, nombre de commandes
- Filtres : année, région, catégorie
- Graphiques : tendances mensuelles, carte choroplèthe par état, top produits
- Export CSV des données filtrées

---

## Modèle de données PostgreSQL

Le schéma relationnel en 3NF comprend 12 tables :

- **Référentiels** : `segment`, `ship_mode`, `region`, `category`
- **Géographie** : `state`, `city`
- **Produits** : `sub_category`, `product`, `product_sub_category`
- **Transactions** : `client`, `orders`, `ligne_order`

---

## Schéma XML

Le fichier XML généré est validé contre deux schémas :
- **DTD** (`superstore.dtd`) — structure et hiérarchie des éléments
- **XSD** (`superstore.xsd`) — types de données (dates, décimaux, entiers)

---

## Licence

Projet académique — HE2B-ISIB 2025-2026. Usage éducatif uniquement.

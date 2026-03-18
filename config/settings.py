from dotenv import load_dotenv
import os
from urllib.parse import quote_plus

# Charger les variables depuis le fichier .env
load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")  # pour psycopg2
DB_PASSWORD_URL = quote_plus(DB_PASSWORD)  # pour SQLAlchemy URL
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

CSV_FILE = os.path.join("data", os.getenv("CSV_FILE", "superstore.csv"))
SQL_FILE = os.path.join("sql", os.getenv("SQL_SCHEMA", "create_superstore.sql"))
XML_OUTPUT = os.path.join("output", "output.xml")  # fichier XML de sortie
DTD_FILE = os.path.join("xml", 'superstore.dtd')
HTML_OUTPUT = os.path.join("output", 'output.html')
XSL_FILE = os.path.join("xml", 'xsl_to_html.xsl')
XSD_FILE = os.path.join("xml", 'superstore.xsd')
JSON_OUTPUT = os.path.join("output", 'output.json')
XSL_JSON_FILE = os.path.join("xml", 'xsl_to_json.xsl')

# Nouvelles configurations RethinkDB
RETHINKDB_HOST = os.getenv("RETHINKDB_HOST")
RETHINKDB_PORT = os.getenv("RETHINKDB_PORT")
RETHINKDB_DB = os.getenv("RETHINKDB_DB")
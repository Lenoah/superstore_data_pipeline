from config.settings import DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME
import psycopg2
import sys

def create_database_if_not_exists(postgres_db=None):
    """
    Crée la base de données PostgreSQL si elle n'existe pas déjà.

    Args:
        postgres_db (str, optional): Nom de la base de données PostgreSQL. Si None, utilise settings.DB_NAME
    """
    db_name = postgres_db if postgres_db is not None else DB_NAME

    try:
        conn = psycopg2.connect(
            dbname="postgres",
            user=DB_USER,
            password=DB_PASSWORD,
            host=DB_HOST,
            port=DB_PORT
        )
        conn.autocommit = True
        cursor = conn.cursor()

        cursor.execute("SELECT 1 FROM pg_database WHERE datname=%s;", (db_name,))
        exists = cursor.fetchone()

        if not exists:
            print(f"📌 Base '{db_name}' absente → création...")
            cursor.execute(f"CREATE DATABASE {db_name};")
            print(f"✅ Base '{db_name}' créée avec succès.")
        else:
            print(f"✔ La base '{db_name}' existe déjà.")

        cursor.close()
        conn.close()

    except Exception as e:
        print(f"❌ Erreur création DB : {e}")
        sys.exit(1)

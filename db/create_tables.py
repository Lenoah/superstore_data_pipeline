from config.settings import SQL_FILE
from sqlalchemy import text

def create_tables(engine):
    try:
        with open(SQL_FILE, 'r', encoding='utf-8') as f:
            sql_script = f.read()

        with engine.connect() as connection:
            connection.execute(text(sql_script))
            connection.commit()

        print(f"📦 Tables créées depuis '{SQL_FILE}'")

    except Exception as e:
        print(f"❌ Erreur création tables : {e}")
        raise

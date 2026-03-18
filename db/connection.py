from sqlalchemy import create_engine
from config.settings import DB_USER, DB_PASSWORD_URL, DB_HOST, DB_PORT, DB_NAME

def get_engine(postgres_db=None):
    """
    Crée et retourne un moteur SQLAlchemy pour la connexion PostgreSQL.

    Args:
        postgres_db (str, optional): Nom de la base de données PostgreSQL. Si None, utilise settings.DB_NAME

    Returns:
        Engine: Instance du moteur SQLAlchemy
    """
    db_name = postgres_db if postgres_db is not None else DB_NAME
    connection_string = f"postgresql://{DB_USER}:{DB_PASSWORD_URL}@{DB_HOST}:{DB_PORT}/{db_name}"
    engine = create_engine(connection_string)
    return engine

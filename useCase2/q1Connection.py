from sqlalchemy import create_engine
from config import USER, PASSWORD, HOST, PORT, DB

def get_engine():
    try:
        engine = create_engine(
            f"postgresql+psycopg2://{USER}:{PASSWORD}@{HOST}:{PORT}/{DB}"
        )
        with engine.connect() as conn:
            print("Connexion réussie !")
        return engine
    except Exception as e:
        print("Erreur de connexion :", e)
        return None


if __name__ == "__main__":
    get_engine()
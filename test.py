import os
from pymongo import MongoClient
from dotenv import load_dotenv

def conectar_mongo():
    try:
        load_dotenv()

        user = os.getenv("MONGO_INITDB_ROOT_USERNAME")
        password = os.getenv("MONGO_INITDB_ROOT_PASSWORD")
        host = os.getenv("MONGO_HOST", "localhost")
        port = os.getenv("MONGO_PORT", "27017")
        db_name = os.getenv("MONGO_DB", "luxortest_db")

        if not user or not password or not db_name:
            raise ValueError("Faltan variables de entorno necesarias.")

        # Construimos la URI
        mongo_uri = f"mongodb://{user}:{password}@{host}:{port}/"

        client = MongoClient(mongo_uri)
        db = client[db_name]

        print("Conexión exitosa a MongoDB")
        return db

    except Exception as e:
        print("Error al conectar:", e)
        return None


if __name__ == "__main__":
    db = conectar_mongo()
    
    if db is not None:
        print("Colecciones:", db.list_collection_names())

from fastapi import FastAPI
from sqlalchemy import text

from app.core.database import engine

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Video Detection API"}


@app.get("/test-db")
def test_db():
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))

        return {
            "status": "success",
            "message": "Connexion PostgreSQL réussie."
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }
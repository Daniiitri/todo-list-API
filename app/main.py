from fastapi import FastAPI
from app.database import Base, engine
import app.models

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/health")
def get_health ():
    return {"status": "ok"}
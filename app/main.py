from fastapi import FastAPI
from sqlmodel import text
from app.database import SessionDep

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/version")
def read_version():
    return {"version": "0.1.0"}

@app.get("/version/db")
def read_db_version(session: SessionDep):
    return {"version": session.scalar(text("SELECT version()"))}

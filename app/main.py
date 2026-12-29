import uuid

from fastapi import FastAPI, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlmodel import select, text

from app.database import SessionDep
from app.models import Club
from app.schema import ClubCreate, ClubUpdate

app = FastAPI(title="Victus Club API")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/version")
def read_version():
    return {"version": "0.1.0"}


@app.get("/version/db")
def read_db_version(session: SessionDep):
    return {"version": session.scalar(text("SELECT version()"))}


@app.post("/clubs", status_code=201)
def create_club(data: ClubCreate, session: SessionDep) -> Club:
    club = Club.model_validate(data)
    session.add(club)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(
            status_code=409, detail="Club with this name already exists"
        )
    session.refresh(club)
    return club


@app.get("/clubs")
def read_clubs(session: SessionDep) -> list[Club]:
    return list(session.exec(select(Club)).all())


@app.get("/clubs/{club_id}")
def read_club(club_id: uuid.UUID, session: SessionDep) -> Club:
    club = session.get(Club, club_id)
    if not club:
        raise HTTPException(status_code=404, detail="Club not found")
    return club

#updating the club and description 
@app.patch("/clubs/{club_id}")
def update_club(club_id: uuid.UUID, data: ClubUpdate, session: SessionDep) -> Club:
    club = session.get(Club, club_id)
    if not club:
        raise HTTPException(status_code=404, detail="Club not found")
    updates = data.model_dump(exclude_unset=True)
    club.sqlmodel_update(updates)

    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(
            status_code=409, detail="Club with this name already exists"
        )
    session.refresh(club)
    return club

import uuid

from fastapi import FastAPI, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlmodel import select, text

from app.database import SessionDep
from app.models import Club, utc_now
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
    return session.exec(select(Club)).all()


@app.get("/clubs/{club_id}")
def read_club(club_id: uuid.UUID, session: SessionDep) -> Club:
    club = session.get(Club, club_id)
    if not club:
        raise HTTPException(status_code=404, detail="Club not found")
    return club

@app.patch("/clubs/{club_id}")
def update_club(
    club_id: uuid.UUID,
    data: ClubUpdate,
    session: SessionDep
) -> Club:

    # 1. Find the club
    club = session.get(Club, club_id)

    # 2. Check whether the club exists
    if not club:
        raise HTTPException(
            status_code=404,
            detail="Club not found"
        )

    # 3. Get only the fields supplied by the user
    changes = data.model_dump(exclude_unset=True)

    if not changes:
        raise HTTPException(
            status_code=422,
            detail="Provide at least one field to update"
        )

    # 4. Validate the club name
    if "name" in changes:
        new_name = changes["name"]

        if new_name is None or not new_name.strip():
            raise HTTPException(
                status_code=422,
                detail="Club name cannot be empty"
            )

        changes["name"] = new_name.strip()

        # 5. Check whether another club uses this name
        existing_club = session.exec(
            select(Club).where(
                Club.name == changes["name"],
                Club.id != club_id
            )
        ).first()

        if existing_club:
            raise HTTPException(
                status_code=409,
                detail="Club with this name already exists"
            )

    # 6. Apply the supplied changes
    for key, value in changes.items():
        setattr(club, key, value)

    # 7. Update the timestamp
    club.updated_at = utc_now()

    # 8. Save changes to the database
    try:
        session.add(club)
        session.commit()
        session.refresh(club)

    except IntegrityError:
        session.rollback()
        raise HTTPException(
            status_code=409,
            detail="Club with this name already exists"
        )

    # 9. Return the updated club
    return club
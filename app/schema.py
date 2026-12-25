from sqlmodel import SQLModel


class ClubCreate(SQLModel):  # no table=True: just the shape of the request
    name: str
    description: str

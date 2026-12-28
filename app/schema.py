from sqlmodel import SQLModel
#updating the club doesn't affect description

class ClubCreate(SQLModel):
    name: str
    description: str


class ClubUpdate(SQLModel):
    name: str | None = None
    description: str | None = None

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.auth import current_user, get_db
from app.models import JournalEntry, User

router = APIRouter(prefix="/journal")


class EntryIn(BaseModel):
    body: str = Field(min_length=1, max_length=5000)


@router.post("", status_code=201)
def create(data: EntryIn, user: User = Depends(current_user),
           db: Session = Depends(get_db)):
    entry = JournalEntry(user_id=user.id, body=data.body)
    db.add(entry)
    db.commit()
    return {"id": entry.id}


@router.get("")
def list_mine(user: User = Depends(current_user), db: Session = Depends(get_db)):
    query = (select(JournalEntry).where(JournalEntry.user_id == user.id)
             .order_by(JournalEntry.id.desc()))
    return [{"id": e.id, "body": e.body, "created_at": e.created_at}
            for e in db.scalars(query)]


@router.delete("/{entry_id}", status_code=204)
def delete(entry_id: int, user: User = Depends(current_user),
           db: Session = Depends(get_db)):
    entry = db.get(JournalEntry, entry_id)
    if not entry or entry.user_id != user.id:
        raise HTTPException(404, "Not found")
    db.delete(entry)
    db.commit()

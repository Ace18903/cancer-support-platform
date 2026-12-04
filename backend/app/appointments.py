from fastapi import APIRouter, Depends, HTTPException
from pydantic import AwareDatetime, BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.auth import current_user, get_db
from app.models import Appointment, User

router = APIRouter(prefix="/appointments")


class AppointmentIn(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    starts_at: AwareDatetime


@router.post("", status_code=201)
def create(data: AppointmentIn, user: User = Depends(current_user),
           db: Session = Depends(get_db)):
    item = Appointment(user_id=user.id, **data.model_dump())
    db.add(item)
    db.commit()
    return {"id": item.id}


@router.get("")
def list_mine(user: User = Depends(current_user), db: Session = Depends(get_db)):
    query = (select(Appointment).where(Appointment.user_id == user.id)
             .order_by(Appointment.starts_at))
    return [{"id": a.id, "title": a.title, "starts_at": a.starts_at}
            for a in db.scalars(query)]


@router.delete("/{item_id}", status_code=204)
def delete(item_id: int, user: User = Depends(current_user),
           db: Session = Depends(get_db)):
    item = db.get(Appointment, item_id)
    if not item or item.user_id != user.id:
        raise HTTPException(404, "Not found")
    db.delete(item)
    db.commit()

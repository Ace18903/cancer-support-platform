import os
from datetime import datetime, timedelta, timezone
from typing import Literal

import jwt
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pwdlib import PasswordHash
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.db import SessionLocal
from app.models import User

router = APIRouter()
hasher = PasswordHash.recommended()
bearer = OAuth2PasswordBearer(tokenUrl="login")
SECRET = os.environ["SECRET_KEY"]


def get_db():
    with SessionLocal() as db:
        yield db


class Register(BaseModel):
    email: EmailStr
    password: str = Field(min_length=12, max_length=128)
    adult: Literal[True]
    consent: Literal[True]


@router.post("/register", status_code=201)
def register(data: Register, db: Session = Depends(get_db)):
    now = datetime.now(timezone.utc)
    db.add(User(email=data.email.lower(), password_hash=hasher.hash(data.password),
                adult_confirmed_at=now, consent_at=now))
    try:
        db.commit()
    except IntegrityError:
        raise HTTPException(409, "Email already registered")
    return {"message": "Account created"}


@router.post("/login")
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.scalar(select(User).where(User.email == form.username.lower()))
    if not user or not hasher.verify(form.password, user.password_hash):
        raise HTTPException(401, "Wrong email or password")
    expires = datetime.now(timezone.utc) + timedelta(minutes=30)
    token = jwt.encode({"sub": str(user.id), "exp": expires}, SECRET, algorithm="HS256")
    return {"access_token": token, "token_type": "bearer"}


def current_user(token: str = Depends(bearer), db: Session = Depends(get_db)) -> User:
    try:
        payload = jwt.decode(token, SECRET, algorithms=["HS256"])
        user = db.get(User, int(payload["sub"]))
    except (jwt.InvalidTokenError, KeyError, ValueError):
        user = None
    if not user:
        raise HTTPException(401, "Please log in again")
    return user


@router.get("/me")
def me(user: User = Depends(current_user)):
    return {"id": user.id, "email": user.email}


@router.delete("/me", status_code=204)
def delete_me(user: User = Depends(current_user), db: Session = Depends(get_db)):
    db.delete(user)
    db.commit()

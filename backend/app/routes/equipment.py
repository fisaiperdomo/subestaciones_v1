from fastapi import APIRouter, HTTPException
from ..db import SessionLocal
from ..models import Substation, Equipment
from pydantic import BaseModel
from typing import List

router = APIRouter()

class SubstationOut(BaseModel):
    id: int
    name: str
    class Config:
        orm_mode = True

@router.get("/substations", response_model=List[SubstationOut])
def list_substations():
    db = SessionLocal()
    subs = db.query(Substation).all()
    db.close()
    return subs

class EquipmentOut(BaseModel):
    id: int
    nomenclatura: str
    circuito: str | None
    tipo: str | None
    ctr: float | None
    ptr: float | None
    class Config:
        orm_mode = True

@router.get("/", response_model=List[EquipmentOut])
def list_equipment(substation_id: int | None = None):
    db = SessionLocal()
    q = db.query(Equipment)
    if substation_id:
        q = q.filter(Equipment.substation_id == substation_id)
    rows = q.all()
    db.close()
    return rows

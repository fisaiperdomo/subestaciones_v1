from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from ..db import SessionLocal
from ..models import Inspection, InspectionItem, RelayMeasurement, RelayComparative, Equipment
from ..utils import calc_ig, convert_meter, compute_diff_pct

router = APIRouter()

class ItemIn(BaseModel):
    key: str
    value_text: Optional[str] = None
    value_number: Optional[float] = None
    comment: Optional[str] = None
    photos: Optional[List[str]] = None

class RelayReadings(BaseModel):
    ia_relay: Optional[float] = None
    ib_relay: Optional[float] = None
    ic_relay: Optional[float] = None
    vdc_relay: Optional[float] = None

class MultimeterReadings(BaseModel):
    ia_meter: Optional[float] = None
    ib_meter: Optional[float] = None
    ic_meter: Optional[float] = None

class InspectionIn(BaseModel):
    user_id: int
    equipment_nomenclatura: str
    substation_id: int
    type: str
    items: Optional[List[ItemIn]] = []
    relay_readings: Optional[RelayReadings] = None
    multimeter_readings: Optional[MultimeterReadings] = None
    ctr: Optional[float] = None
    ptr: Optional[float] = None
    final_photos: Optional[List[str]] = None

@router.post("/")
def create_inspection(payload: InspectionIn):
    # minimal validations
    if not payload.final_photos or len(payload.final_photos) < 2:
        raise HTTPException(status_code=422, detail="Final frontal and posterior photos required")
    db = SessionLocal()
    eq = db.query(Equipment).filter(Equipment.nomenclatura == payload.equipment_nomenclatura).first()
    if not eq:
        # create equipment as minimal
        eq = Equipment(nomenclatura=payload.equipment_nomenclatura, substation_id=payload.substation_id, ctr=payload.ctr, ptr=payload.ptr)
        db.add(eq)
        db.commit()
        db.refresh(eq)
    else:
        # if ctr/ptr provided, update equipment
        changed = False
        if payload.ctr and (eq.ctr is None or float(payload.ctr) != float(eq.ctr)):
            eq.ctr = payload.ctr; changed = True
        if payload.ptr and (eq.ptr is None or float(payload.ptr) != float(eq.ptr)):
            eq.ptr = payload.ptr; changed = True
        if changed:
            db.add(eq); db.commit()
    ins = Inspection(user_id=payload.user_id, equipment_id=eq.id, substation_id=payload.substation_id, type=payload.type)
    db.add(ins); db.commit(); db.refresh(ins)
    # save items
    for it in payload.items or []:
        ii = InspectionItem(inspection_id=ins.id, item_key=it.key, value_text=it.value_text, value_number=it.value_number, comment=it.comment, photo_url=(it.photos[0] if it.photos else None))
        db.add(ii)
    db.commit()

    # relevador-specific: calc ig and comparatives
    if payload.type.upper() == "RELEVADOR":
        mr = payload.multimeter_readings
        rr = payload.relay_readings
        if mr and mr.ia_meter is not None and mr.ib_meter is not None and mr.ic_meter is not None:
            ig_calc = calc_ig(mr.ia_meter, mr.ib_meter, mr.ic_meter)
            rm = RelayMeasurement(inspection_id=ins.id, name="Ig_calc", value=ig_calc, unit="A")
            db.add(rm)
        # compare Ia
        if rr and mr:
            # use equipment ctr/ptr for conversion (multimeter * ctr for current)
            factor = eq.ctr if (payload.ctr is None and eq.ctr is not None) else (payload.ctr or eq.ctr)
            if factor:
                converted_ia = convert_meter(mr.ia_meter, factor)
            else:
                converted_ia = None
            diff_pct, flagged = compute_diff_pct(rr.ia_relay, converted_ia)
            comp = RelayComparative(inspection_id=ins.id, parameter="Ia", value_relay=rr.ia_relay, value_meter=mr.ia_meter, value_meter_converted=converted_ia, difference_pct=diff_pct or None, flagged=flagged)
            db.add(comp)
    db.commit()
    db.close()
    return {"inspection_id": ins.id, "message": "created"}

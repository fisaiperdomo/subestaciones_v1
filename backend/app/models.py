from sqlalchemy import Column, Integer, String, Text, DateTime, Numeric, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from .db import Base
import datetime

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    role = Column(String, default="user")
    full_name = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class Substation(Base):
    __tablename__ = "substations"
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)

class Equipment(Base):
    __tablename__ = "equipment"
    id = Column(Integer, primary_key=True)
    nomenclatura = Column(String, unique=True, nullable=False)
    circuito = Column(String)
    substation_id = Column(Integer, ForeignKey("substations.id"))
    marca = Column(String)
    modelo = Column(String)
    serie = Column(String)
    tipo = Column(String)
    ctr = Column(Numeric)
    ptr = Column(Numeric)
    raw_data = Column(Text)

class Inspection(Base):
    __tablename__ = "inspections"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    equipment_id = Column(Integer, ForeignKey("equipment.id"))
    substation_id = Column(Integer, ForeignKey("substations.id"))
    type = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class InspectionItem(Base):
    __tablename__ = "inspection_items"
    id = Column(Integer, primary_key=True)
    inspection_id = Column(Integer, ForeignKey("inspections.id"))
    item_key = Column(String)
    value_text = Column(String)
    value_number = Column(Numeric)
    comment = Column(Text)
    photo_url = Column(Text)
    flagged = Column(Boolean, default=False)

class RelayMeasurement(Base):
    __tablename__ = "relay_measurements"
    id = Column(Integer, primary_key=True)
    inspection_id = Column(Integer, ForeignKey("inspections.id"))
    name = Column(String)
    value = Column(Numeric)
    unit = Column(String)

class RelayComparative(Base):
    __tablename__ = "relay_comparatives"
    id = Column(Integer, primary_key=True)
    inspection_id = Column(Integer, ForeignKey("inspections.id"))
    parameter = Column(String)
    value_relay = Column(Numeric)
    value_meter = Column(Numeric)
    value_meter_converted = Column(Numeric)
    difference_pct = Column(Numeric)
    flagged = Column(Boolean, default=False)

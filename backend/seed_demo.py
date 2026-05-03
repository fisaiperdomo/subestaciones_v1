from app.db import SessionLocal, init_db
from app import models
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
def seed():
    init_db()
    db = SessionLocal()
    # create users
    u1 = models.User(username="master", password_hash=pwd_context.hash("masterpass"), role="master", full_name="Master User")
    u2 = models.User(username="admin", password_hash=pwd_context.hash("adminpass"), role="admin", full_name="Admin User")
    u3 = models.User(username="user", password_hash=pwd_context.hash("userpass"), role="user", full_name="Field User")
    db.add_all([u1,u2,u3])
    # substations
    s = models.Substation(name="La Entrada")
    db.add(s)
    db.commit()
    # equipment example
    e = models.Equipment(nomenclatura="LEC-32L62", circuito="LEC-L362", substation_id=1, marca="SCHNEIDER", modelo="FVR3122025A", tipo="INTERRUPTOR", ctr=200, ptr=11000)
    db.add(e)
    db.commit()
    db.close()

if __name__ == "__main__":
    seed()

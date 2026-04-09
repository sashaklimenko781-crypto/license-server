from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 🔑 проверка лицензии
@app.post("/check")
def check_license(key: str, hwid: str, db: Session = Depends(get_db)):
    license = db.query(models.License).filter(models.License.key == key).first()

    if not license:
        return {"status": "error", "message": "invalid key"}

    if not license.is_active:
        return {"status": "error", "message": "disabled"}

    # привязка к устройству
    if license.hwid is None:
        license.hwid = hwid
        db.commit()

    elif license.hwid != hwid:
        return {"status": "error", "message": "another device"}

    return {
        "status": "ok",
        "plan": license.plan
    }

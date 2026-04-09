from database import SessionLocal
from models import License

db = SessionLocal()

license = License(
    key="PRO-123",
    email="you@mail.com",
    plan="PRO"
)

db.add(license)
db.commit()

print("готово")

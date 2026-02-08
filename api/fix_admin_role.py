from db.session import SessionLocal
from models.user import User, UserRole

db = SessionLocal()

u = db.query(User).filter(User.email == "admin@test.com").first()
if not u:
    print("admin@test.com not found")
else:
    print("Before:", u.email, u.role)
    u.role = UserRole.admin
    db.commit()
    db.refresh(u)
    print("After:", u.email, u.role)

db.close()

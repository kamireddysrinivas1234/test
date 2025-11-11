
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.db import Base
import app.models  # register models in metadata
from app.routers import users as users_mod
from app.schemas import UserCreate
from app import security
def test_router_direct_success_and_list_tmpdb(tmp_path, monkeypatch):
    monkeypatch.setattr(security, "hash_password", lambda _: "stub::secret1")
    dbfile = Path(tmp_path) / "router.db"
    engine = create_engine(f"sqlite:///{dbfile.as_posix()}")
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
    db = SessionLocal()
    payload = UserCreate(username="validuser", email="valid@example.com", password="secret1")
    user = users_mod.create_user(payload, db)
    assert user.username == "validuser"
    items = users_mod.list_users(db)
    assert any(u.username == "validuser" for u in items)
    db.close()

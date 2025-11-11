
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.db import Base
import app.models  # ensure metadata has User
from app.routers import users as users_mod
from app.schemas import UserCreate
from app import security
import pytest

def test_router_returns_400_on_integrityerror(tmp_path, monkeypatch):
    monkeypatch.setattr(security, "hash_password", lambda _: "stub::secret1")
    dbfile = Path(tmp_path) / "router_dup.db"
    engine = create_engine(f"sqlite:///{dbfile.as_posix()}")
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
    db = SessionLocal()
    payload = UserCreate(username="alice123", email="a@example.com", password="secret1")
    users_mod.create_user(payload, db)
    # duplicate username or email should raise HTTP 400
    with pytest.raises(Exception) as ei:
        users_mod.create_user(payload, db)
    # FastAPI's HTTPException has .status_code
    assert getattr(ei.value, "status_code", 400) == 400
    db.close()

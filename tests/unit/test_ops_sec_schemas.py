
import pytest, math
from app import operations as ops
from pydantic import ValidationError
from app.schemas import CalcRequest, UserCreate
from app import security
class StubCtx:
    @staticmethod
    def hash(s: str) -> str: return f"stub::{s}"
    @staticmethod
    def verify(s: str, h: str) -> bool: return h == f"stub::{s}"
def test_operations_and_schemas_and_security(monkeypatch):
    assert ops.add(2,3)==5 and ops.subtract(7,2)==5 and ops.multiply(3,4)==12
    assert ops.divide(9,3)==3 and math.isclose(ops.divide(1,4),0.25,rel_tol=1e-9)
    with pytest.raises(ZeroDivisionError): ops.divide(1,0)
    with pytest.raises(ValidationError): CalcRequest(a=1,b=2,op="pow")
    _ = UserCreate(username="alice123", email="alice@example.com", password="secret1")
    monkeypatch.setattr(security, "pwd_context", StubCtx())
    h = security.hash_password("secret1")
    assert security.verify_password("secret1", h)
    assert not security.verify_password("nope", h)

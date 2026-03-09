import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine, select
from app.main import app
from app.database import get_session
from app.models import Trend

# Use an in-memory SQLite database for tests
sqlite_url = "sqlite://"
engine = create_engine(sqlite_url, connect_args={"check_same_thread": False})

@pytest.fixture(name="session")
def session_fixture():
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session
    SQLModel.metadata.drop_all(engine)

@pytest.fixture(name="client")
def client_fixture(session: Session):
    def get_session_override():
        return session
    
    app.dependency_overrides[get_session] = get_session_override
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()

def test_get_trends_empty(client: TestClient):
    response = client.get("/trends/")
    assert response.status_code == 200
    assert response.json() == []

def test_refresh_trends_background(client: TestClient):
    response = client.post("/trends/refresh")
    assert response.status_code == 200
    assert "started in the background" in response.json()["message"]

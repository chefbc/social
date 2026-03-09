import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine, select
from app.main import app
from app.database import get_session
from app.models import Idea, IdeaStatus, Trend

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

def test_create_idea(client: TestClient):
    response = client.post("/ideas/", json={"title": "Test Idea", "description": "Test Description"})
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Idea"
    assert data["status"] == IdeaStatus.DRAFT

def test_update_idea_status(client: TestClient):
    # First create
    resp = client.post("/ideas/", json={"title": "Original", "description": "Desc"})
    idea_id = resp.json()["id"]
    
    # Then update
    patch_resp = client.patch(f"/ideas/{idea_id}", json={"status": "approved"})
    assert patch_resp.status_code == 200
    assert patch_resp.json()["status"] == IdeaStatus.APPROVED

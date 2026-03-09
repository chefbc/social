import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from app.main import app
from app.database import get_session
from app.models import Idea, GeneratedContent, Trend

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

def test_distribute_content_success(client: TestClient, session: Session):
    # Setup: Create content
    idea = Idea(title="Test", description="Desc")
    session.add(idea)
    session.commit()
    
    content = GeneratedContent(idea_id=idea.id, post_text="Post")
    session.add(content)
    session.commit()
    session.refresh(content)
    
    response = client.post(f"/content/post/{content.id}")
    assert response.status_code == 200
    data = response.json()
    assert "results" in data
    assert len(data["results"]) == 4 # Twitter, Meta, TikTok, YouTube
    assert all(r["status"] == "success" for r in data["results"])

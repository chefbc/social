import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from app.main import app
from app.database import get_session
from app.models import Idea, IdeaStatus, GeneratedContent, Trend

sqlite_url = "sqlite://"
engine = create_engine(sqlite_url, connect_args={"check_same_thread": False})

@pytest.fixture(name="session")
def session_fixture():
    # Important: Import all models to register with metadata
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

def test_generate_content_success(client: TestClient, session: Session):
    # Setup: Create an approved idea
    idea = Idea(title="Test Idea", description="Test Description", status=IdeaStatus.APPROVED)
    session.add(idea)
    session.commit()
    session.refresh(idea)
    
    response = client.post(f"/content/generate/{idea.id}")
    assert response.status_code == 200
    data = response.json()
    assert "post_text" in data
    assert data["idea_id"] == idea.id
    
    # Check status update
    updated_idea = session.get(Idea, idea.id)
    assert updated_idea.status == IdeaStatus.COMPLETE

from fastapi.testclient import TestClient
import pytest
from app.database import get_db
from app.main import app
from app.config import settings
from sqlalchemy import create_engine    
from sqlalchemy.ext.declarative import declarative_base 
from sqlalchemy.orm import sessionmaker
from app.database import Base

sqlalchemy_database_url=f'postgresql+psycopg2://{settings.database_username}:{settings.database_password}@{settings.database_hostname}:{settings.database_port}/{settings.database_name} Test'

engine=create_engine(sqlalchemy_database_url)

Testingsessionlocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)

# Base.metadata.create_all(bind=engine)

    
@pytest.fixture(scope="module")
def session():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db=Testingsessionlocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture(scope="module")
def client(session):
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    def override_get_db():
        try:
            yield session
        finally:
            session.close()
    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)



@pytest.fixture
def test_user(client):
    user_data={"email": "login@example.com", "password": "testpassword"}
    response = client.post("/users/", json=user_data)
    assert response.status_code == 201
    new_user = response.json()
    new_user["password"] = user_data["password"]
    return new_user

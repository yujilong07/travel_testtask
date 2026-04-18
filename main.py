from fastapi import Depends, FastAPI
from database import Base, engine
from routes import projects, places
from auth import authenticate

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Travel Planner")

app.include_router(projects.router, dependencies=[Depends(authenticate)])
app.include_router(places.router, dependencies=[Depends(authenticate)])

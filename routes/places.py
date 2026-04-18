from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Place, Project
from schemas import PlaceCreate, PlaceOut, PlaceUpdate
from services.art_api import get_artwork

router = APIRouter(prefix="/projects/{project_id}/places", tags=["places"])


@router.post("/", response_model=PlaceOut, status_code=201)
async def add_place(project_id: int, payload: PlaceCreate, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    if len(project.places) >= 10:
        raise HTTPException(status_code=400, detail="Project already has 10 places")

    if any(p.external_id == payload.external_id for p in project.places):
        raise HTTPException(status_code=400, detail="This artwork is already in the project")

    title = await get_artwork(payload.external_id)
    if title is None:
        raise HTTPException(status_code=404, detail=f"Artwork {payload.external_id} not found")

    place = Place(
        project_id=project_id,
        external_id=payload.external_id,
        title=title,
        notes=payload.notes,
    )
    db.add(place)
    db.commit()
    db.refresh(place)
    return place


@router.get("/", response_model=list[PlaceOut])
def list_places(project_id: int, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project.places


@router.get("/{place_id}", response_model=PlaceOut)
def get_place(project_id: int, place_id: int, db: Session = Depends(get_db)):
    place = db.query(Place).filter(Place.id == place_id, Place.project_id == project_id).first()
    if not place:
        raise HTTPException(status_code=404, detail="Place not found")
    return place


@router.patch("/{place_id}", response_model=PlaceOut)
def update_place(project_id: int, place_id: int, payload: PlaceUpdate, db: Session = Depends(get_db)):
    place = db.query(Place).filter(Place.id == place_id, Place.project_id == project_id).first()
    if not place:
        raise HTTPException(status_code=404, detail="Place not found")

    if payload.notes is not None:
        place.notes = payload.notes
    if payload.is_visited is not None:
        place.is_visited = payload.is_visited

    if all(p.is_visited for p in place.project.places):
        place.project.is_completed = True

    db.commit()
    db.refresh(place)
    return place

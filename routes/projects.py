from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Project, Place
from schemas import ProjectCreate, ProjectOut, ProjectUpdate
from services.art_api import get_artwork

router = APIRouter(prefix="/projects", tags=["projects"])


@router.post("/", response_model=ProjectOut, status_code=201)
async def create_project(payload: ProjectCreate, db: Session = Depends(get_db)):
    project = Project(
        name=payload.name,
        description=payload.description,
        start_date=payload.start_date,
    )
    db.add(project)
    db.commit()
    db.refresh(project)

    for place_data in payload.places:
        title = await get_artwork(place_data.external_id)
        if title is None:
            raise HTTPException(status_code=404, detail=f"Artwork {place_data.external_id} not found")

        place = Place(
            project_id=project.id,
            external_id=place_data.external_id,
            title=title,
            notes=place_data.notes,
        )
        db.add(place)

    db.commit()
    db.refresh(project)
    return project


@router.get("/", response_model=list[ProjectOut])
def list_projects(db: Session = Depends(get_db)):
    return db.query(Project).all()

@router.get("/{project_id}", response_model=ProjectOut)
def get_project(project_id: int, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project


@router.put("/{project_id}", response_model=ProjectOut)
def update_project(project_id: int, update_model: ProjectUpdate, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    if update_model.name is not None:
        project.name = update_model.name
    if update_model.description is not None:
        project.description = update_model.description
    if update_model.start_date is not None:
        project.start_date = update_model.start_date

    db.commit()
    db.refresh(project)
    return project


@router.delete("/{project_id}", status_code=204)
def delete_project(project_id: int, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    if any(place.is_visited for place in project.places):
        raise HTTPException(status_code=409, detail="Cannot delete project with visited places")

    db.delete(project)
    db.commit()

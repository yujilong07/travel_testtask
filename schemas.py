from datetime import date, datetime
from pydantic import BaseModel


# ── Place ─────────────────────────────────────────────────────────────────────

class PlaceCreate(BaseModel):
    external_id: int
    notes: str | None = None


class PlaceUpdate(BaseModel):
    notes: str | None = None
    is_visited: bool | None = None


class PlaceOut(BaseModel):
    id: int
    project_id: int
    external_id: int
    title: str
    notes: str | None
    is_visited: bool
    created_at: datetime

    model_config = {"from_attributes": True}


# ── Project ───────────────────────────────────────────────────────────────────

class ProjectCreate(BaseModel):
    name: str
    description: str | None = None
    start_date: date | None = None
    places: list[PlaceCreate] = []


class ProjectUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    start_date: date | None = None


class ProjectOut(BaseModel):
    id: int
    name: str
    description: str | None
    start_date: date | None
    is_completed: bool
    created_at: datetime
    places: list[PlaceOut] = []

    model_config = {"from_attributes": True}

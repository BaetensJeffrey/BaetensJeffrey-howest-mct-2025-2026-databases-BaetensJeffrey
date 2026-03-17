from typing import List, Annotated
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from database import get_session
from models.birdspotting import BirdSpotting, BirdSpottingCreate, BirdSpottingRead
from repositories.birdspotting import BirdSpottingRepository

router = APIRouter(prefix="/birdspotting", tags=["Bird Spotting"])

def get_spotting_repository(
    session: Annotated[Session, Depends(get_session)],
) -> BirdSpottingRepository:
    return BirdSpottingRepository(session)

@router.get("/", response_model=List[BirdSpottingRead])
async def get_all_spottings(repo: Annotated[BirdSpottingRepository, Depends(get_spotting_repository)]):
    return repo.get_all()

@router.get("/{spotting_id}", response_model=BirdSpottingRead)
async def get_spotting(spotting_id: int, repo: Annotated[BirdSpottingRepository, Depends(get_spotting_repository)]):
    item = repo.get_one(spotting_id)
    if not item:
        raise HTTPException(status_code=404, detail="Observation not found")
    return item

@router.post("/", response_model=BirdSpottingRead)
async def add_spotting(payload: BirdSpottingCreate, repo: Annotated[BirdSpottingRepository, Depends(get_spotting_repository)]):
    return repo.insert(payload)
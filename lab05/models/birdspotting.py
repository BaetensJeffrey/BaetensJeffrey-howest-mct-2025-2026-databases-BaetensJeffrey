from datetime import datetime
from typing import Optional, List
from sqlmodel import Field, Relationship, SQLModel
from models.birds import Bird

class BirdSpottingBase(SQLModel):
    bird_id: int = Field(foreign_key="bird.id")
    spotted_at: datetime = Field(default_factory=datetime.utcnow)
    location: str
    observer_name: str
    notes: Optional[str] = None

class BirdSpotting(BirdSpottingBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    
    # Relationship to link back to the Bird
    bird: Optional[Bird] = Relationship()

class BirdSpottingCreate(BirdSpottingBase):
    pass

class BirdSpottingRead(BirdSpottingBase):
    id: int
    bird: Optional[Bird] = None
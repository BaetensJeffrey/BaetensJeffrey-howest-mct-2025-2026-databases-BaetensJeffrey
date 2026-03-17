from sqlmodel import Session, select
from models.birdspotting import BirdSpotting, BirdSpottingCreate

class BirdSpottingRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_all(self):
        # We don't need an explicit join here because SQLModel 
        # Relationship handles the lazy loading for the response model
        statement = select(BirdSpotting)
        return self.session.exec(statement).all()

    def get_one(self, spotting_id: int):
        return self.session.get(BirdSpotting, spotting_id)

    def insert(self, payload: BirdSpottingCreate):
        item = BirdSpotting.model_validate(payload)
        self.session.add(item)
        self.session.commit()
        self.session.refresh(item)
        return item
from uuid import UUID
from sqlalchemy.orm import Session
from app.models.detection import Detection

class DetectionRepository:

    @staticmethod
    def get_all(db: Session):
        return db.query(Detection).all()

    @staticmethod
    def get_by_video(db: Session, video_id: UUID):
        return db.query(Detection).filter(
            Detection.video_id == video_id
        ).all()

    @staticmethod
    def create(db: Session, detection: Detection):
        db.add(detection)
        db.commit()
        db.refresh(detection)
        return detection
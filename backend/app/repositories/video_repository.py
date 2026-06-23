from uuid import UUID
from sqlalchemy.orm import Session
from app.models.video import Video

class VideoRepository:

    @staticmethod
    def get_all(db: Session):
        return db.query(Video).all()

    @staticmethod
    def get_by_id(db: Session, video_id: UUID):
        return db.query(Video).filter(Video.id == video_id).first()

    @staticmethod
    def get_by_user(db: Session, user_id: UUID):
        return db.query(Video).filter(Video.user_id == user_id).all()

    @staticmethod
    def create(db: Session, video: Video):
        db.add(video)
        db.commit()
        db.refresh(video)
        return video
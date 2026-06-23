from uuid import UUID
from sqlalchemy.orm import Session
from app.models.notification import Notification

class NotificationRepository:

    @staticmethod
    def get_by_user(db: Session, user_id: UUID):
        return db.query(Notification).filter(
            Notification.user_id == user_id
        ).all()

    @staticmethod
    def create(db: Session, notification: Notification):
        db.add(notification)
        db.commit()
        db.refresh(notification)
        return notification
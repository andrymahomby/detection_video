from uuid import UUID
from sqlalchemy.orm import Session
from app.models.report import Report

class ReportRepository:

    @staticmethod
    def get_by_video(db: Session, video_id: UUID):
        return db.query(Report).filter(
            Report.video_id == video_id
        ).first()

    @staticmethod
    def create(db: Session, report: Report):
        db.add(report)
        db.commit()
        db.refresh(report)
        return report
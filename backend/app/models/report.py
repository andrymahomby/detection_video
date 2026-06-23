from sqlalchemy import Column, Text, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.core.database import Base


class Report(Base):
    __tablename__ = "reports"

    id = Column(UUID(as_uuid=True), primary_key=True)

    video_id = Column(UUID(as_uuid=True), ForeignKey("videos.id"))

    report_path = Column(Text)

    generated_at = Column(DateTime)

    video = relationship("Video", back_populates="reports")
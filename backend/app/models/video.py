from sqlalchemy import Column, String, Text, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.core.database import Base


class Video(Base):
    __tablename__ = "videos"

    id = Column(UUID(as_uuid=True), primary_key=True)

    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))

    filename = Column(String(255))

    file_path = Column(Text)

    upload_date = Column(DateTime)

    status = Column(String(50))

    user = relationship("User", back_populates="videos")

    detections = relationship("Detection", back_populates="video")

    reports = relationship("Report", back_populates="video")
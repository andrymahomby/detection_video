from sqlalchemy import Column, String, Integer, Numeric, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.core.database import Base


class Detection(Base):
    __tablename__ = "detections"

    id = Column(UUID(as_uuid=True), primary_key=True)

    video_id = Column(UUID(as_uuid=True), ForeignKey("videos.id"))

    object_name = Column(String(100))

    confidence = Column(Numeric(5, 2))

    frame_number = Column(Integer)

    timestamp_detected = Column(Numeric(10, 2))

    video = relationship("Video", back_populates="detections")
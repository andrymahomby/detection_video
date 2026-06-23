from sqlalchemy import Column, String, Text, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.core.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True)

    username = Column(String(100), nullable=False, unique=True)

    email = Column(String(255), nullable=False, unique=True)

    password_hash = Column(Text, nullable=False)

    role = Column(String(50))

    created_at = Column(DateTime)

    videos = relationship("Video", back_populates="user")

    notifications = relationship("Notification", back_populates="user")
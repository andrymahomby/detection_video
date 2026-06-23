from sqlalchemy import Column, Text, Boolean, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.core.database import Base


class Notification(Base):
    __tablename__ = "notifications"

    id = Column(UUID(as_uuid=True), primary_key=True)

    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))

    message = Column(Text)

    is_read = Column(Boolean)

    created_at = Column(DateTime)

    user = relationship("User", back_populates="notifications")
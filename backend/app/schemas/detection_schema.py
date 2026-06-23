from uuid import UUID

from decimal import Decimal

from pydantic import BaseModel


class DetectionBase(BaseModel):

    object_name: str

    confidence: Decimal

    frame_number: int

    timestamp_detected: Decimal


class DetectionResponse(DetectionBase):

    id: UUID

    video_id: UUID

    model_config = {
        "from_attributes": True
    }
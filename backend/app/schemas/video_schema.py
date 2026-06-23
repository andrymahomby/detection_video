from uuid import UUID
from datetime import datetime
from pydantic import BaseModel

class VideoBase(BaseModel):

    filename: str

    status: str

class VideoCreate(VideoBase):
    pass

class VideoResponse(VideoBase):

    id: UUID

    user_id: UUID

    file_path: str

    upload_date: datetime

    model_config = {
        "from_attributes": True
    }
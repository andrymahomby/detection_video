from uuid import UUID

from datetime import datetime

from pydantic import BaseModel


class ReportResponse(BaseModel):

    id: UUID

    video_id: UUID

    report_path: str

    generated_at: datetime

    model_config = {
        "from_attributes": True
    }
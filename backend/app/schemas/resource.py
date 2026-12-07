from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class ResourceBase(BaseModel):
    title: str
    category: str
    url: str
    description: str | None = None

class ResourceCreate(ResourceBase):
    pass

class ResourceUpdate(ResourceBase):
    pass

class ResourceResponse(BaseModel):
    id: UUID
    title: str
    category: str
    url: str
    description: str | None
    created_at: datetime

    model_config = {
        "from_attributes": True
    }

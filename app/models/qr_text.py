from pydantic import BaseModel, field_validator
import json

class QrText(BaseModel):
    name: str | None
    weight: str | None
    composition: str | None
    date: str | None
    guid: str | None
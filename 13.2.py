from pydantic import BaseModel,ConfigDict,Field,field_validator
from dataclasses import dataclass
from typing import Literal

class Ticket(BaseModel):
    model_config = ConfigDict(extra="forbid")
    ticket_id: int =Field(strict=True,gt=0)
    description: str
    priority: Literal["Low", "Medium", "High"]
    status: Literal["Open", "Closed", "In Progress"]

    @field_validator("description")
    @classmethod
    def validate_description(cls,value):
        value=value.strip()

        if not value:
            raise ValueError("Description cannot be empty")
        return value

    # Example usage
data = {
    "ticket_id": 101,
    "priority": "High",
    "status": "Closed",
    "description": "User cannot log in with SSO.",
}
ticket = Ticket(**data)

print(ticket)
print(ticket.model_dump())
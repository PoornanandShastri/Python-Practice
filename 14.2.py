# - Read CSV using csv.DictReader.
# - Handle missing CSV files.
# - Convert ticket_id from string to integer.
# - Handle invalid ticket IDs such as "10q".
# - Validate records using Pydantic.
# - Reject invalid priority and status.
# - Reject empty descriptions.
# - Return a list of validated Ticket objects.

import csv
from pydantic import BaseModel, ConfigDict, Field, field_validator
from typing import Literal

class Ticket(BaseModel):
    model_config = ConfigDict(extra="forbid")
    ticket_id: int = Field(gt=0)
    description: str
    priority: Literal["Low", "Medium", "High"]
    status: Literal["Open", "Closed", "In Progress"]

    @field_validator("description")
    @classmethod
    def validate_description(cls,value):
        value = value.strip()
        if not value:
            raise ValueError("Description cannot be empty")

        return value

def read_tickets(file_path):
    try:
        with open(file_path,"r",newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            data=[]
            for row in reader:
                validated_ticket = Ticket.model_validate(row)
                data.append(validated_ticket)

            return data
    except FileNotFoundError:
        raise FileNotFoundError(f"Could not find {file_path}") 

tickets=read_tickets("tickets.csv")
for ticket in tickets:
    print(ticket)
    print(type(ticket))
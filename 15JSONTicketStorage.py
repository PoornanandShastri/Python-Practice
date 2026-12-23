# Requirements:
# - Import the json module.
# - Open the JSON file using with open().
# - Read data using json.load().
# - Handle FileNotFoundError.
# - Iterate through the JSON records.
# - Validate each record using Ticket.model_validate().
# - Append validated objects to a list.
# - Return the list.


from pydantic import BaseModel,field_validator,Field,ConfigDict
from typing import Literal
import json

class Tickets(BaseModel):
    ticket_id: int= Field(gt=0)
    description :str
    priority : Literal["Low", "Medium", "High"]
    status : Literal["Open", "Closed", "In Progress"]

    @field_validator("description")
    @classmethod
    def validate_description(cls,value):
        value = value.strip()
        if not value:
            raise ValueError("Description cannot be empty") 
        return value

def read_tickets(file_path):
    try:
        with open(file_path,"r", encoding="utf-8") as file:
            reader = json.load(file)
            data=[]
            for row in reader:
                validated_ticket = Tickets.model_validate(row)
                data.append(validated_ticket)

            return data
    except FileNotFoundError:
        raise FileNotFoundError(f"Could not find {file_path}")



def save_tickets(tickets, file_path):
    data = []
    for ticket in tickets:
        data.append(ticket.model_dump())
    with open(file_path,"w",encoding="utf-8") as file:
        
        json.dump(data,file,indent=4)

    return "Tickets Saved"

ticket = read_tickets("tickets.json")

save_tickets(ticket,"output_tickets.json")

tckt=read_tickets("output_tickets.json")
for t in tckt:
    print(t)
# Requirements:
# ticket must be a dictionary
# 1. ticket_id must exist.
# - ID must be an integer.
# 2. description must exist and not be empty.
# 3. priority must be Low, Medium, or High.
# 4. status must be Open, Closed, or In Progress.
# 5. Raise ValueError for invalid data.
# 6. Return "Ticket is valid" if all checks pass.

ticket = {
    "ticket_id": 101,
    "description": "Application login failure",
    "priority": "High",
    "status": "Open"
}

def validate_ticket(ticket):

    if not isinstance(ticket,dict):
        raise ValueError("Ticket is not in dictonary")
    
    req_keys = {"ticket_id", "description", "priority","status"}
    missing_keys = req_keys - ticket.keys()
    if missing_keys:
        raise ValueError(f"Missing required keys: {missing_keys}")
    if not isinstance(ticket["ticket_id"], int) or isinstance(ticket["ticket_id"], bool):
        raise ValueError("ticket_id must be an integer")
    if ticket["ticket_id"] <= 0:
        raise ValueError("ticket_id must be an positive integer ")
    if not isinstance(ticket["description"],str) or not ticket["description"].strip():
         raise ValueError("description must be text ")
    if ticket["priority"] not in ["Low","Medium","High"]:
        raise ValueError("Invalid priority")
    if ticket["status"] not in ["Open","Closed","In Progress"]:
        raise ValueError("Invalid status")
    return "Ticket is valid"

data= validate_ticket(ticket)
print(data)
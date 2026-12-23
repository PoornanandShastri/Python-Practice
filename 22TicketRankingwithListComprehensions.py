# Your task is to solve the four coding questions from Exercise 22:
# 1. Extract High-priority tickets.
# 2. Extract ticket IDs with confidence greater than or equal to 0.85.
# 3. Create tuples containing each ticket's ID and confidence.
# 4. Extract High-priority tickets with confidence greater than 0.90.

tickets = [
    {"ticket_id": 101, "priority": "High", "confidence": 0.95},
    {"ticket_id": 102, "priority": "Medium", "confidence": 0.65},
    {"ticket_id": 103, "priority": "High", "confidence": 0.88},
    {"ticket_id": 104, "priority": "Low", "confidence": 0.45},
    {"ticket_id": 105, "priority": "Medium", "confidence": 0.92},
    {"ticket_id": 106, "priority": "High", "confidence": 0.78}
]

high_priority = [ticket for ticket in tickets if ticket["priority"] == "High"]
confidence_high= [ticket["ticket_id"] for ticket in tickets if ticket['confidence'] >= 0.85]

ticket_ID_confidence=[(ticket["ticket_id"],ticket["confidence"] )for ticket in tickets]
high_priority_confidence = [ticket for ticket in tickets 
                            if ticket["priority"] == "High" and ticket['confidence'] >=0.90
                            ]
print(high_priority)
print(confidence_high)
print(ticket_ID_confidence)
print(high_priority_confidence)
# Requirements:
# 1. Accept a list of ticket dictionaries.
# 2. Iterate through the tickets using a for loop.
# 3. Use yield to return each ticket individually.
# 4. Call the function and store the generator object.
# 5. Iterate over the generator and print each ticket.
# 6. Print the type of the generator object.

tickets = [
    {"ticket_id": 101, "priority": "High"},
    {"ticket_id": 102, "priority": "Medium"},
    {"ticket_id": 103, "priority": "Low"},
    {"ticket_id": 104, "priority": "High"}
]

def generate_tickets(tickets):
    for ticket in tickets:
        yield ticket

tckt=generate_tickets(tickets)

for i in tckt:
    print(i)

print(type(tckt))
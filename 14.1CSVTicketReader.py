# Requirements:
# 1. Open the CSV file using Python.
# 2. Read all rows using csv.DictReader.
# 3. Convert the rows into a list of dictionaries.
# 4. Return the list.
# 5. Handle FileNotFoundError if the file does not exist.

import csv
#from pathlib import Path


def read_tickets(file_path):
    try:
        #path = Path(file_path)
        with open(file_path,"r",newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            data=[]
            for row in reader:
                try:
                    row["ticket_id"]= int(row["ticket_id"])
                except ValueError:
                    raise ValueError(f"Invalid ticket id:{row['ticket_id']}") from None
                data.append(row)

            return data
    except FileNotFoundError:
        raise FileNotFoundError(f"Could not find {file_path}") 

data1=read_tickets("tickets.csv")
print(data1)
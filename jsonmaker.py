import json

bank = {
    "balance": 1000,
    "pin": "1234"
}

with open("bank_data.json", "w") as file:
    json.dump(bank, file, indent=4)
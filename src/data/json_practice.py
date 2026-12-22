import json
claim = {
    "claim_id" : "CLM1001",
    "customer" : "Rahul",
    "vehicle" : "Hyundai Creta",
    "claim_amount" : 75000,
    "status" : "Pending"
}
with open("data/raw/claim.json", "w") as file:
    json.dump(claim, file, indent = 4)
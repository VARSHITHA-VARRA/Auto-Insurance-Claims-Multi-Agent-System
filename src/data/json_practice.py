import json
claim = {
    "claim_id" : "CLM1001",
    "customer" : "Rahul",
    "vehicle" : "Hyundai Creta",
    "claim_amount" : 75000,
    "status" : "Pending"
}
json_data = json.dumps(claim, indent = 4)
print(json_data)
print(type(json_data))
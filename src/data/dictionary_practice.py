claim = {
    "claim_id" : "CLM1001",
    "customer_name" : "Rahul",
    "claim_amount" : 75000,
    "claim_status" : "Pending",
    "vehicle_details" : {
        "brand" : "Hyundai",
        "model" : "Creta",
        "year" : 2023,
    }
}
print(claim["customer_name"])
print(claim["vehicle_details"]["brand"])
print(claim["vehicle_details"]["year"])
claim["claim_status"] = "Approved"
print(claim["claim_status"])

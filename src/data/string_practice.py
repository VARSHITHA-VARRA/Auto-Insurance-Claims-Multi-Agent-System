description = "  MY HYUNDAI CAR WAS DAMAGED  "
description_1 = description.strip().lower()
cleaned_description = description_1.replace("damaged", "accident damaged")
print("cleaned description: ", cleaned_description)
print(cleaned_description.split())


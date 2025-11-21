

# write a script that takes common name as input, I will validate if this region is accurate based on the csv file.
# If it's correct, print associated WEHEALTHCID

import pandas as pd

# Load CSV
df = pd.read_csv("tanzania_region_data.csv")

common_name_col = "Common Name"   #
wehealth_id_col = "WEHEALTHCID"
region_col = "Region_Json"
# UI
user_input = input("Enter the Common Name: ").strip()

# Validate
if user_input in df[common_name_col].values:
    # Get the row for the given common name
    row = df[df[common_name_col] == user_input].iloc[0]
    wehealth_id = row[wehealth_id_col]
    associated_region = row[region_col]


    print(f"The associated Wehealth ID is: {wehealth_id}. The associated Region is: {associated_region}")
else:
    print("Region not found in CSV")



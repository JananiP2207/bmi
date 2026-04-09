import pandas as pd
import json

csv_file = "synthetic_bmi_dataset.csv"
json_file = "synthetic_bmi_dataset.json"

df = pd.read_csv(csv_file)
df.to_json(json_file, orient="records")
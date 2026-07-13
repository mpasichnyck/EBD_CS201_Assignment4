import csv
import json
csv_data=[]
json_data={}
with open("global_sales.csv", "r") as file:
    csv_data=list(csv.DictReader(file))
with open("regional_tariffs.json", "r") as file:
    json_data=json.load(file)
import csv
import json
csv_data=[]
json_data={}
with open("global_sales.csv", "r") as file:
    csv_data=list(csv.DictReader(file))
with open("regional_tariffs.json", "r") as file:
    json_data=json.load(file)
for row in csv_data:
    if row["quantity"]=="N/A":
        row["quantity"]=0
    if row["revenue"]=="N/A":
        row["revenue"]=0
    row["revenue"]=float(row["revenue"])
    row["quantity"]=int(row["quantity"])
for row in json_data:
    if json_data[row]=="N/A":
        json_data[row]=0
    json_data[row] = float(json_data[row])
for row in csv_data:
    tariff=json_data[row["region"]]
    row["net_profit"]=row["revenue"]-(row["revenue"]*(tariff/100))
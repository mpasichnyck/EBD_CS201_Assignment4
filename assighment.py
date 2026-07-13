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
with open("new_files/cleaned_sales_updated.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=['transaction_id','date','region','product_category','quantity','revenue', 'net_profit'])
    writer.writeheader()
    writer.writerows(csv_data)
net_profits={}
for i in csv_data:
    if i["product_category"] in net_profits:
        continue
    else:
        net_profits[i["product_category"]]=0
for i in csv_data:
    for j in net_profits:
        if i["product_category"] == j:
            net_profits[j]+=i["net_profit"]
            net_profits[j]=round(net_profits[j],2)
average_profits={}
print(net_profits)
for i in csv_data:
    if i["product_category"] in average_profits:
        continue
    else:
        average_profits[i["product_category"]]={"revenue": 0, "amount": 0, "average_profit": 0}
for profit in net_profits:
    for revenue in average_profits:
        if profit==revenue:
            average_profits[profit]["revenue"]+=net_profits[profit]
for category in csv_data:
    for amount in average_profits:
        if category["product_category"]==amount:
            average_profits[amount]["amount"]+=1
for category in average_profits:
    average_profits[category]["average_profit"]=round(average_profits[category]["revenue"]/average_profits[category]["amount"], 2)






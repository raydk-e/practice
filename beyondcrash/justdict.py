#** Find category wise revenue*/

commpany = [{"name": "TCS", "category": "IT", "revenue": 4000},
            {"name": "Mahindra", "category": "Auto", "revenue": 3000},
            {"name": "Wipro", "category": "IT", "revenue": 2000},
            {"name": "Suzuki", "category": "Auto", "revenue": 6000},]

category_revenue = {}
for item in commpany:
    category_revenue[item["category"]] = category_revenue.get(item["category"], 0)+ item["revenue"]

print(category_revenue)


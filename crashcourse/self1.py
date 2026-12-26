results =[
    {"company":"tcs", "category":"IT", "revenue":60000},
    {"company":"NVIDIA", "category":"Hardware", "revenue":1000000},
    {"company":"Apple", "category":"Phone", "revenue":1500000},
    {"company":"Samsung", "category":"Electronics", "revenue":1800000},
    {"company":"Accenture", "category":"IT", "revenue":80000},
    {"company":"Infosys", "category":"IT", "revenue":40000},
    {"company":"AMD", "category":"Hardware", "revenue":900000},
    {"company":"LG", "category":"Electronics", "revenue":1300000},

]

revenue_by_category = {}

for result in results:
    # print(result.get("category"))
    cat = result.get("category")
    rev = result.get("revenue")

    revenue_by_category[cat] =  revenue_by_category.get(cat,0) + rev

print(revenue_by_category)

max_rev = -1

for cat in revenue_by_category:
    if revenue_by_category[cat] > max_rev:
        max_rev = revenue_by_category[cat]
        max_cat = cat

print(max_cat)


maxrev_cat =  max(revenue_by_category, key=revenue_by_category.get)

print(f" Maximum revenue Category : {max_cat}")

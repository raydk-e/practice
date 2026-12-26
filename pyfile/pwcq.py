
from collections import defaultdict
some_num = [1,4,7,0,23,12,34]

# total_"revenue"= 0
# num = 0


# for i in range(len(comp_data)):
#     rev_amt = comp_data[i]["revenue"]
#     total_"revenue" += rev_amt
#     num+= 1


# print(f"Total "revenue" is  = {total_"revenue"}")
# print (f"Average "revenue" is = {total_"revenue"/num}")

#---------------------------------------------


# for item in comp_data:
#     print(item ["revenue"])

# revenues = [item["revenue"] for item in comp_data]
# print(sum(revenues))

# for item in some_num:
#     print(item)

# comp_data =[
#     {"company": "pwc", "revenue": 3000},
#     {"company": "tcs", "revenue": 13000},
#     {"company": "HCL", "revenue": 6000},
#     {"company": "Accenture", "revenue": 16000},
#     {"company": "Infosys", "revenue": 9000},
# ]
# def total_revenue(comp_data):
#     revenues =  [item["revenue"] for item in comp_data]
#     total = sum(revenues)
#     average =  total/len(revenues)

#     for item in comp_data:
#         if item["revenue"] == max(revenues):
#             max_comp = item["company"]
#         if item["revenue"] == min(revenues):
#             min_comp = item["company"]
#     print(f"Total Revenue  = {total} and  Average revenue = {total/len(comp_data)}")
#     print(f"maximum company = {max_comp}, minimum company = {min_comp} ")
#     above_avg = [item["company"] for item in comp_data if item["revenue"] > average]
#     print(f"Above average company {above_avg}")

# total_revenue(comp_data)


# words = ["python", "data", "architecture", "sql"]

# longest_word = max(words, key = len)

# print(longest_word)

#-------------------------------------------------

# transactions = [
#     {"company": "tcs", "revenue": "13000 USD", "status": "active"},
#     {"company": "pwc", "revenue": "3000 USD", "status": "inactive"},
#     {"company": "HCL", "revenue": "6000 USD", "status": "active"},
#     {"company": "Accenture", "revenue": "16000 USD", "status": "active"},
# ]

# def process_transactions(transactions):
#     #------------Solution 1
#     # comp = {}
#     # for item in transactions:
#     #     keys = item["company"]
#     #     values = int(item ["revenue"].split()[0])
#     #     if item["status"] == "active":
#     #         comp[keys] =  values

#     # --------------Solution -2
#     comp = {item["company"]: int(item["revenue"].split()[0])
#             for item in transactions
#             if item["status"] == "active"
#     }
#     return comp


# active_company = process_transactions(transactions)
# print(f"Active Companies are : {active_company}")

dataset = [
    {"company": "tcs", "revenue": 13000, "sector": "IT"},
    {"company": "pwc", "revenue": 3000, "sector": "Consulting"},
    {"company": "HCL", "revenue": 6000, "sector": "IT"},
    {"company": "Accenture", "revenue": 16000, "sector": "Consulting"},
    {"company": "Infosys", "revenue": 9000, "sector": "IT"},
]

# def aggregate_by_sector(dataset):
#     agg_rev ={}
#     for item in dataset:
#         sector = item["sector"]
#         revenue = item["revenue"]

#         if sector not in agg_rev:
#             agg_rev[sector] = revenue
#         else:
#             agg_rev[sector] += revenue



# #     print(agg_rev)

# agg_rev = defaultdict(int)
# for item in dataset:
#     print(item)
#     agg_rev[item["sector"]] += item["revenue"]

# print(dict(agg_rev))


# # aggregate_by_sector(dataset)
raw_records = [
    {"name": "tcs", "rev": "13000 USD", "dept": "IT", "active": True},
    {"name": "pwc", "rev": "3000 USD", "dept": "Consulting", "active": False},
    {"name": "HCL", "rev": "6000 USD", "dept": "IT", "active": True},
    {"name": "Accenture", "rev": "16000 USD", "dept": "Consulting", "active": True},
    {"name": "Infosys", "rev": "9000 USD", "dept": "IT", "active": True},
]

my_dict = defaultdict(int)
for item in raw_records:
    if item.get("dept")== "IT" or item.get("dept")== "Consulting":
        my_dict[item.get("dept")] = item.get("rev")
print(my_dict)

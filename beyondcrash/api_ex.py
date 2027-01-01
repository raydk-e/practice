import os
import requests
from dotenv import load_dotenv
import json

load_dotenv()

key= os.getenv("IPSTACK_ACCESS_KEY")


url = "https://api.apilayer.net/ipstack/134.201.250.155"

params ={
    "access_key": key
}

res = requests.get(url,params=params)

print(res.status_code)

# print(res.json())


res_dict = res.json()
with open ("ipstack.json", 'w') as file:
    json.dump(res_dict, file, indent=4)
print(res_dict['location']['capital'])

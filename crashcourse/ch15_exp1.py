import requests

url = 'https://api.github.com/search/repositories?q=language:python&sort=stars'

res = requests.get(url)

print("Status Code : ", res.status_code)

res_dict = res.json()

print(res_dict)

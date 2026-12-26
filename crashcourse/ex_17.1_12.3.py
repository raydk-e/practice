# 17-1. Other Languages: Modify the API call in python_repos.py so it generates
# a chart showing the most popular projects in other languages . Try languages
# such as JavaScript, Ruby, C, Java, Perl, Haskell, and Go
"""
import requests
import pygal
from pygal.style import LightColorizedStyle as LCS, LightenStyle as LS

languages = ['JavaScript', 'Ruby', 'C', 'Java', 'Perl', 'Haskell', 'Go' ]

for language in languages:

    url = f'https://api.github.com/search/repositories?q=language:{language}&sort=stars'

    responses = requests.get(url)

    responses_dict = responses.json()
    # print(responses_dict.keys())

    lsist_of_responses =  responses_dict['items']

    names, stars = [] , []
    for res_dict in lsist_of_responses:
        names.append(res_dict['name'])
        stars.append(res_dict['stargazers_count'])

    my_style = LS("#333366", base_style=LCS )
    my_config = pygal.Config()
    my_config.x_label_rotation = 45
    my_config.show_legend = False
    my_config.title_font_size = 24
    my_config.label_font_size = 14
    my_config.major_label_font_size = 18
    my_config.truncate_label = 15
    my_config.show_y_guides = False
    my_config.width = 1000

    chart = pygal.Bar(my_config, style = my_style)
    chart.title = f'Most-Starred {language} Projects on GitHub'
    chart.x_labels = names

    chart.add('',stars)
    chart.render_to_file(f'/home/deepak/projects/practice/practice/crashcourse/ex_17.1{language}.svg')
print("finished creating the Charts")
"""

# 17-2. Active Discussions: Using the data from hn_submissions.py, make a bar
# chart showing the most active discussions currently happening on Hacker
# News . The height of each bar should correspond to the number of comments
# each submission has . The label for each bar should include the submission’s title,
# and each bar should act as a link to the discussion page for that submissio
'''
import pygal
import requests
from pygal.style import LightColorizedStyle as LCS, LightenStyle as LS
url1 = f"https://hacker-news.firebaseio.com/v0/topstories.json"

re =  requests.get(url1)
print("Status Code: ", re.status_code)
re_dict = re.json()
# print(re_dict)

titles, plotdict = [], []
for items in re_dict[:30]:
    url =  f"https://hacker-news.firebaseio.com/v0/item/{items}.json"
    newr = requests.get(url)
    # print("Internal Status Code :", newr.status_code)
    newr_dict = newr.json()
    titles.append(newr_dict['title'])
    plotdict.append({"value": newr_dict["descendants"], "xlink": f"https://news.ycombinator.com/item?id={items}",})

my_style = LS("#333366", base_style=LCS )
my_config= pygal.Config()
my_config.x_label_rotation = 45
my_config.show_legend = False
my_config.title_font_size = 24
my_config.label_font_size = 14
my_config.major_label_font_size = 18
my_config.truncate_label = 15
my_config.show_y_guides = False
my_config.width = 1000
chart = pygal.Bar(my_config, style = my_style)
chart.title = f'Most- discussed topic on HackerRank'
chart.x_labels = titles
chart.add('',plotdict)
chart.render_to_file(f'/home/deepak/projects/practice/practice/crashcourse/ex_17.1_hacker.svg')
print("finished creating the Charts")

'''

# 17-3. Testing python_repos.py: In python_repos.py, we printed the value
# of status_code to make sure the API call was successful . Write a program
# called test_python_repos.py, which uses unittest to assert that the value
# of status_code is 200 . Figure out some other assertions you can make—for
# example, that the number of items returned is expected and that the total
# number of repositories is greater than a certain amount

import requests
import unittest



url = f'https://api.github.com/search/repositories?q=language:python&sort=stars'


responses = requests.get(url)

responses_dict = responses.json()
print(responses_dict.keys())

lsist_of_responses =  responses_dict['items']

print(len(lsist_of_responses))

class StatusTest(unittest.TestCase):

    def test_response_status(self):
        status =  responses.status_code
        self.assertEqual(status, 200)
    def test_num_items(self):
        num_items = len(lsist_of_responses)
        self.assertEqual(num_items, 30)
    def test_repo_count(self):
        repo_count = responses_dict["total_count"]
        self.assertGreater(repo_count,5)


if __name__ == "__main__":
    unittest.main()

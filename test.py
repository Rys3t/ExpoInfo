import requests
from bs4 import BeautifulSoup

url = 'https://www.tainex.com.tw/event'
headers = {'User-Agent': 'Mozilla/5.0'}
response = requests.get(url, headers=headers)
response.encoding = 'utf-8'

# print('status code: ' + response.status_code)
print(response.text[:500])  # 看是不是正確 HTML 內容

# soup = BeautifulSoup(response.text, 'html.parser')
# event_list = soup.select('.news-list li')
# print(len(event_list))  # 應該要大於 0
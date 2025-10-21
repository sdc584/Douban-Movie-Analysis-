import requests
from bs4 import BeautifulSoup
import pandas as pd
import random
import time


def get_weather_data(city_code):
    url = f'https://www.weather.com.cn/weather/101310101.shtml'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36'}

    # 获取网页内容并处理编码，避免乱码
    response = requests.get(url, headers=headers)
    response.encoding = 'utf-8'  # 确保正确解码
    soup = BeautifulSoup(response.text, 'html.parser')

    # 获取当前天气
    current_weather = None
    current_condition = None
    try:
        # 检查页面结构是否有更新
        current_weather = soup.find('div', class_='t').find('p', class_='tem').get_text()
        current_condition = soup.find('div', class_='wea').get_text()
    except AttributeError:
        print("无法找到当前天气信息，可能是页面结构发生了变化")

    # 获取未来天气预报
    future_weather = []
    for item in soup.find_all('li', class_='sky'):
        date = item.find('h1').get_text()
        weather_condition = item.find('p', class_='wea').get_text()
        temperature = item.find('p', class_='tem').get_text()
        future_weather.append([date, weather_condition, temperature])

    return current_weather, current_condition, future_weather


# 示例：爬取北京的天气数据
city_code = '101010100'  # 北京的城市代码
current_weather, current_condition, future_weather = get_weather_data(city_code)

# 打印当前天气
if current_weather and current_condition:
    print(f"当前天气：{current_weather}，状态：{current_condition}")
else:
    print("当前天气信息未能成功获取")

# 将未来天气数据存储到DataFrame
weather_df = pd.DataFrame(future_weather, columns=["日期", "天气状况", "温度"])

# 保存为 CSV 文件
weather_df.to_csv('weather_data.csv', index=False, encoding='utf-8-sig')

print("天气数据已保存为 weather_data.csv")
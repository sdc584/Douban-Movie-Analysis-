import requests
from jsonpath import jsonpath
import json
from openpyxl import Workbook

# 创建一个 Excel 工作簿
wb = Workbook()
ws = wb.active
ws.title = "News Data"
ws.append(["Title", "URL"])  # 添加表头

def get_data(url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36'
    }
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        print(f"Error fetching data from {url}: {e}")
        return None

def parse_data(data):
    try:
        json_str = data[data.find('data_callback(') + len('data_callback('):data.rfind(')')]
        json_data = json.loads(json_str)
        titles = jsonpath(json_data, '$..title')
        urls = jsonpath(json_data, '$..docurl')
        if titles and urls:
            for title, url in zip(titles, urls):
                ws.append([title, url])  # 将数据写入 Excel 表格
        else:
            print("No data found.")
    except (json.JSONDecodeError, IndexError) as e:
        print(f"Error parsing data: {e}")

def main():
    base_url = "https://news.163.com/special/cm_yaowen20200213_0{}/?callback=data_callback"
    for i in range(2, 6):
        print(f"========== 当前是第{i}页 ==========")
        url = base_url.format(i)
        page_data = get_data(url)
        if page_data:
            parse_data(page_data)

    # 保存 Excel 文件
    wb.save("news_data.xlsx")
    print("数据已保存到 news_data.xlsx")

if __name__ == '__main__':
    main()


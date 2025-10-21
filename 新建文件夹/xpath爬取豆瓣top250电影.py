import requests
from bs4 import BeautifulSoup
import xlwt

def main():
    baseurl = "https://movie.douban.com/top250?start="
    datalist = getData(baseurl)
    savepath = "豆瓣电影Top250.xls"
    saveData(datalist, savepath)

def getData(baseurl):
    datalist = []
    session = requests.Session()
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
        "Referer": "https://movie.douban.com/",
        "Accept-Language": "en-US,en;q=0.9"
    }

    for i in range(0, 10):
        url = baseurl + str(i * 25)
        html = askURL(url, session, headers)
        if html:
            soup = BeautifulSoup(html, "html.parser")
            for item in soup.find_all('div', class_="item"):
                data = []
                link = item.find('a')['href']
                data.append(link)
                imgSrc = item.find('img')['src']
                data.append(imgSrc)
                titles = item.find_all('span', class_="title")
                if len(titles) == 2:
                    ctitle = titles[0].get_text()
                    data.append(ctitle)
                    otitle = titles[1].get_text().replace("/", "")
                    data.append(otitle)
                else:
                    data.append(titles[0].get_text())
                    data.append(' ')
                rating = item.find('span', class_="rating_num").get_text()
                data.append(rating)
                judgeNum = item.find('span', class_="").get_text().replace("人评价", "")
                data.append(judgeNum)
                inq = item.find('span', class_="inq")
                if inq:
                    inq = inq.get_text().replace("。", "")
                    data.append(inq)
                else:
                    data.append(" ")
                bd = item.find('p', class_="").get_text().strip()
                bd = bd.replace("<br/>", "").replace("/", "")
                data.append(bd)
                datalist.append(data)
    return datalist

def askURL(url, session, headers):
    try:
        response = session.get(url, headers=headers)
        response.raise_for_status()
        html = response.text
    except requests.RequestException as e:
        print(e)
        html = ""
    return html

def saveData(datalist, savepath):
    print("save.......")
    book = xlwt.Workbook(encoding="utf-8", style_compression=0)
    sheet = book.add_sheet('豆瓣电影Top250', cell_overwrite_ok=True)
    col = ("电影详情链接", "图片链接", "影片中文名", "影片外国名", "评分", "评价数", "概况", "相关信息")
    for i in range(0, 8):
        sheet.write(0, i, col[i])

    for i in range(len(datalist)):
        data = datalist[i]
        for j in range(0, 8):
            sheet.write(i + 1, j, data[j])
    book.save(savepath)

if __name__ == "__main__":
    main()
    print("爬取完毕！")
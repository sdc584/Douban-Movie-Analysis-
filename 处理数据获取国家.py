import pandas as pd
import re

# 输入文件路径
input_file = r'E:\pythonspace\pythonProject\大数据融合课设\豆瓣电影Top250.xls'
# 中间文件路径
intermediate_file = r'E:\pythonspace\pythonProject\大数据融合课设\extracted_data.csv'
# 输出文件路径
output_file = r'E:\pythonspace\pythonProject\大数据融合课设\split_countries_with_movie_titles.csv'

# 读取Excel文件
df = pd.read_excel(input_file, engine='xlrd')

# 初始化列表存储结果
results = []

# 提取国家名字的模式
pattern_multiple_years = re.compile(r'\d{4}\(([\u4e00-\u9fa5A-Za-z\s]+)\)')
pattern_single_year = re.compile(r'\d{4}\s+([\u4e00-\u9fa5A-Za-z\s]+)')

# 提取国家名字并保留影片中文名、评分和评价数
for i, row in df.iterrows():
    movie_name = row['影片中文名']
    rating = row['评分']
    num_reviews = row['评价数']
    info = row['相关信息']
    countries = []

    matches_multiple_years = pattern_multiple_years.findall(info)
    matches_single_year = pattern_single_year.findall(info)

    if matches_multiple_years:
        for match in matches_multiple_years:
            country_info = match.strip()
            # 使用正则表达式来匹配国家名字，并过滤掉非国家名字的信息
            countries.extend(re.findall(r'[\u4e00-\u9fa5A-Za-z]+', country_info))
    elif matches_single_year:
        for match in matches_single_year:
            country_info = match.strip()
            # 使用正则表达式来匹配国家名字，并过滤掉非国家名字的信息
            countries.extend(re.findall(r'[\u4e00-\u9fa5A-Za-z]+', country_info))
    else:
        print(f"第 {i + 1} 行数据未被处理: {info}")

    # 过滤掉明显不是国家名字的词
    countries = [c for c in countries if not re.search(
        r'剧情|爱情|科幻|动作|犯罪|惊悚|历史|喜剧|奇幻|冒险|音乐|战争|悬疑|同性|歌舞|家庭|传记|运动|纪录片|武侠|古装|恐怖|情色|儿童|西部|灾难|动画',
        c)]

    # 将结果添加到列表中
    results.append({'影片中文名': movie_name, '国家': ' '.join(countries), '评分': rating, '评价数': num_reviews})

# 创建新的DataFrame存储结果
df_results = pd.DataFrame(results)

# 写入结果到中间CSV文件
df_results.to_csv(intermediate_file, index=False, encoding='utf-8-sig')

print(f'影片中文名、国家名字、评分和评价数已提取并保存到 {intermediate_file}')

# 读取中间CSV文件
df = pd.read_csv(intermediate_file)

# 初始化列表存储拆分后的结果
split_results = []

# 拆分国家名字并保留影片中文名、评分和评价数
for index, row in df.iterrows():
    movie_title = row['影片中文名']
    rating = row['评分']
    num_reviews = row['评价数']
    countries = row['国家'].split()
    for country in countries:
        split_results.append({'影片中文名': movie_title, '国家': country, '评分': rating, '评价数': num_reviews})

# 创建新的DataFrame，并保留重复项
df_split_results = pd.DataFrame(split_results)

# 写入拆分后的结果到最终CSV文件
df_split_results.to_csv(output_file, index=False, encoding='utf-8-sig')

print(f'影片中文名、国家名字、评分和评价数已拆分并保存到 {output_file}')

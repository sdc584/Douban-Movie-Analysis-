import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.font_manager import FontProperties

# 设置绘图风格
sns.set(style="whitegrid")

# 设置中文字体，确保正确显示中文字符
font_path = 'C:/Windows/Fonts/simsun.ttc'  # 替换为宋体的字体路径
font_prop = FontProperties(fname=font_path)

# 输入文件路径
input_file = r'E:\pythonspace\pythonProject\大数据融合课设\split_countries_with_movie_titles.csv'

# 读取CSV文件
df = pd.read_csv(input_file)

# 统计每个国家的出现频率
country_counts = df['国家'].value_counts()

# 绘制前10个国家出现频率的柱状图
plt.figure(figsize=(12, 6))
sns.barplot(x=country_counts.head(10).index, y=country_counts.head(10).values, palette='viridis')
plt.title('前10个国家在电影数据中的频率', fontproperties=font_prop)
plt.xlabel('国家', fontproperties=font_prop)
plt.ylabel('频率', fontproperties=font_prop)
plt.xticks(rotation=45, fontproperties=font_prop)
plt.show()

# 按国家分组统计电影数量
country_movie_counts = df.groupby('国家')['影片中文名'].nunique()

# 绘制国家电影数量的分布图
plt.figure(figsize=(12, 6))
sns.histplot(country_movie_counts, bins=30, kde=True, color='skyblue')
plt.title('各国家电影数量分布', fontproperties=font_prop)
plt.xlabel('电影数量', fontproperties=font_prop)
plt.ylabel('频率', fontproperties=font_prop)
plt.show()

# 绘制评分与评价数的散点图
# 将无穷大值转换为NaN
df['评分'].replace([float('inf'), -float('inf')], float('nan'), inplace=True)
df['评价数'].replace([float('inf'), -float('inf')], float('nan'), inplace=True)

plt.figure(figsize=(12, 6))
sns.scatterplot(x='评分', y='评价数', data=df)
plt.title('评分与评价数的关系', fontproperties=font_prop)
plt.xlabel('评分', fontproperties=font_prop)
plt.ylabel('评价数', fontproperties=font_prop)
plt.show()

# 创建透视表来显示国家和电影数量的关系
country_movie_pivot = df.pivot_table(values='影片中文名', index='国家', aggfunc='count')

# 筛选出中国大陆、中国香港和中国台湾的电影，去重处理
china_movies = df[df['国家'].isin(['中国大陆', '中国香港', '中国台湾'])].drop_duplicates(subset=['影片中文名'])

# 按评分排序并选择前10部电影
top10_china_movies = china_movies.sort_values(by='评分', ascending=False).head(10)

# 绘制中国大陆、中国香港和中国台湾评分前10部电影的评分柱状图
plt.figure(figsize=(12, 6))
sns.barplot(x=top10_china_movies['影片中文名'], y=top10_china_movies['评分'], palette='coolwarm')
plt.ylim(9.25, 9.8)  # 设置纵坐标范围
plt.yticks([9.3, 9.4, 9.5, 9.6, 9.7, 9.8])  # 细化纵坐标刻度
plt.title('中国大陆、中国香港和中国台湾评分前10部的电影', fontproperties=font_prop)
plt.xlabel('电影名', fontproperties=font_prop)
plt.ylabel('评分', fontproperties=font_prop)
plt.xticks(rotation=45, fontproperties=font_prop)
plt.show()

# 筛选出美国的电影，去重处理
us_movies = df[df['国家'] == '美国'].drop_duplicates(subset=['影片中文名'])

# 按评分排序并选择前10部电影
top10_us_movies = us_movies.sort_values(by='评分', ascending=False).head(10)

# 绘制美国评分前10部电影的评分柱状图
plt.figure(figsize=(12, 6))
sns.barplot(x=top10_us_movies['影片中文名'], y=top10_us_movies['评分'], palette='viridis')
plt.ylim(9.25, 9.8)  # 设置纵坐标范围
plt.yticks([9.3, 9.4, 9.5, 9.6, 9.7, 9.8])  # 细化纵坐标刻度
plt.title('美国评分前10部的电影', fontproperties=font_prop)
plt.xlabel('电影名', fontproperties=font_prop)
plt.ylabel('评分', fontproperties=font_prop)
plt.xticks(rotation=45, fontproperties=font_prop)
plt.show()

import pandas as pd
import matplotlib.pyplot as plt

# 读取特征文件
df = pd.read_csv("primer_features.csv")

# 设置中文字体（避免乱码，如果无中文可跳过）
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用于正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False    # 用来正常显示负号

# 画出GC含量的分布
plt.figure(figsize=(8,5))
df[df['Success']==1]['GC'].hist(alpha=0.6, label='好引物', bins=10, color='green')
df[df['Success']==0]['GC'].hist(alpha=0.6, label='坏引物', bins=10, color='red')
plt.legend()
plt.xlabel('GC含量 (%)')
plt.ylabel('引物数量')
plt.title('GC含量分布：好引物 vs 坏引物')
plt.savefig('gc_distribution.png')  # 保存图片，后面写报告用
plt.show()

# 画出Tm的分布
plt.figure(figsize=(8,5))
df[df['Success']==1]['Tm'].hist(alpha=0.6, label='好引物', bins=10, color='green')
df[df['Success']==0]['Tm'].hist(alpha=0.6, label='坏引物', bins=10, color='red')
plt.legend()
plt.xlabel('Tm (°C)')
plt.ylabel('引物数量')
plt.title('Tm分布：好引物 vs 坏引物')
plt.savefig('tm_distribution.png')
plt.show()

# 查看3'端GC个数
print("3'末端GC个数统计：")
print(df.groupby('Success')['tail_GC'].describe())
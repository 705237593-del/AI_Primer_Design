import pandas as pd
from day4_1_features import extract_single_features   

# 1. 读取数据
df = pd.read_csv("all_primers.csv")
print("原始数据前5行：")
print(df.head())

# 2. 提取特征并拆分成多列
features = df["Forward_Seq"].apply(extract_single_features)
# features 是一个Series，每个元素是元组
df_features = pd.DataFrame(features.tolist(), 
                           columns=["length", "GC", "Tm", "tail_GC", "homopolymer"])
# 3. 合并回原DataFrame
df = pd.concat([df, df_features], axis=1)

# 4. 保存为新的CSV
df.to_csv("primer_features.csv", index=False)
print("\n特征提取完成！已保存 primer_features.csv")
print(df[["Forward_Seq", "length", "GC", "Tm", "tail_GC", "homopolymer", "Success"]].head())
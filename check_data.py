import pandas as pd

df = pd.read_csv("all_primers.csv")

# 1. 检查缺失值
print("缺失值统计：")
print(df.isnull().sum())

# 2. 检查标签分布
print("\n标签分布：")
print(df['Success'].value_counts())

# 3. 抽查几条序列的字符是否只有 ATCG
import re
def is_valid_dna(seq):
    return bool(re.fullmatch('[ATCG]+', seq))

bad_fwd = df[~df['Forward_Seq'].apply(is_valid_dna)]
bad_rev = df[~df['Reverse_Seq'].apply(is_valid_dna)]
if len(bad_fwd)==0 and len(bad_rev)==0:
    print("\n✅ 所有序列均为纯ATCG字符，格式正确。")
else:
    print("\n⚠️ 发现非法字符，请检查以下行：")
    print(bad_fwd, bad_rev)

# 4. 查看前几条完整数据
print("\n数据集前5行：")
print(df.head().to_string())
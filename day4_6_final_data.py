import pandas as pd
from day4_2_self_comp import self_comp_score  # 假设你保存了Day2的函数
# 如果Day2没做，可以跳过加入self_comp，只检查现有数据

# 读取数据
df = pd.read_csv("primer_features.csv")

# 计算self_comp并加入
df['self_comp'] = df['Forward_Seq'].apply(self_comp_score)

# 更新特征列列表
feature_cols = ['length', 'GC', 'Tm', 'tail_GC', 'homopolymer', 'self_comp']

# 检查缺失值
print("缺失值统计：")
print(df[feature_cols + ['Success']].isnull().sum())

# 计算数值列均值，仅填充数值列
numeric_means = df.mean(numeric_only=True)
df.fillna(numeric_means, inplace=True)

# 保存最终特征文件
df.to_csv("primer_features_final.csv", index=False)
print("\n最终特征数据前5行：")
print(df[['Forward_Seq'] + feature_cols + ['Success']].head())

print("\n数据集维度：", df.shape)
print("正样本数：", df[df['Success']==1].shape[0])
print("负样本数：", df[df['Success']==0].shape[0])
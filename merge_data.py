import pandas as pd

# 读取正负样本
df_pos = pd.read_csv("positive_primers.csv")
df_neg = pd.read_csv("negative_primers.csv")

print("正样本数量:", len(df_pos))
print("负样本数量:", len(df_neg))

# 纵向拼接
df_all = pd.concat([df_pos, df_neg], ignore_index=True)

# 随机打乱顺序（可选，方便后续划分训练集）
df_all = df_all.sample(frac=1, random_state=42).reset_index(drop=True)

df_all.to_csv("all_primers.csv", index=False)
print("合并完成！总样本数:", len(df_all))
print("\n数据集预览（随机6行）：")
print(df_all.sample(6, random_state=1).to_string())
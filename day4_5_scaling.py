import pandas as pd
from sklearn.preprocessing import StandardScaler
import joblib

# 读取数据
df = pd.read_csv("primer_features.csv")

# 定义特征列（暂时忽略自身互补分数，可以后续加入）
feature_cols = ['length', 'GC', 'Tm', 'tail_GC', 'homopolymer']
X = df[feature_cols]
y = df['Success']

# 查看标准化前数据
print("标准化前数据前5行：")
print(X.head())

# 创建标准化器并拟合数据
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 将标准化后的数据转为DataFrame以便查看
X_scaled_df = pd.DataFrame(X_scaled, columns=feature_cols)
print("\n标准化后数据前5行：")
print(X_scaled_df.head())

# 保存标准化器，非常重要，预测时必须使用相同的scaler
joblib.dump(scaler, 'scaler.pkl')
print("\n标准化器已保存为 scaler.pkl")
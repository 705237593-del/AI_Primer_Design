import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# 读取数据
df = pd.read_csv('primer_features.csv')

# 查看数据前5行
print("数据集前5行：")
print(df.head())

# 特征列和标签列
feature_cols = ['length', 'GC', 'Tm', 'tail_GC', 'homopolymer']
X = df[feature_cols]   # 特征矩阵
y = df['Success']      # 标签

# 划分训练集（80%）和测试集（20%）
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print(f"\n训练集样本数: {len(X_train)}")
print(f"测试集样本数: {len(X_test)}")
print(f"训练集正样本比例: {y_train.mean():.2f}")
print(f"测试集正样本比例: {y_test.mean():.2f}")

# 保存这些变量供后续使用（用joblib）
import joblib
joblib.dump((X_train, X_test, y_train, y_test), 'data_split.pkl')
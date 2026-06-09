import pandas as pd
import joblib
import matplotlib.pyplot as plt

# 1. 加载数据和模型
df = pd.read_csv("primer_features.csv")
feature_cols = ['length', 'GC', 'Tm', 'tail_GC', 'homopolymer']
model = joblib.load("primer_scorer.pkl")   # 如果上周忘了保存，就用第5周的变量 model

# 2. 获取特征重要性
importance = model.feature_importances_

# 3. 打印数值
for name, imp in zip(feature_cols, importance):
    print(f"{name}: {imp:.4f}")

# 4. 画图
plt.figure(figsize=(8,5))
plt.bar(feature_cols, importance, color='skyblue')
plt.title("XGBoost 特征重要性")
plt.ylabel("重要性分数")
plt.tight_layout()
plt.savefig("feature_importance.png", dpi=150)
plt.show()
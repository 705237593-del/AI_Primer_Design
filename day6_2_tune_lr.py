import pandas as pd
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score
from sklearn.preprocessing import StandardScaler
import numpy as np

# 1. 准备数据（与上周完全相同）
df = pd.read_csv("primer_features.csv")
feature_cols = ['length', 'GC', 'Tm', 'tail_GC', 'homopolymer']
X = df[feature_cols].values
y = df['Success'].values

# 如果数据未标准化，先标准化
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 划分
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42)

# 2. 定义要尝试的学习率
lrs = [0.01, 0.1, 0.3]
results = []

for lr in lrs:
    model = xgb.XGBClassifier(learning_rate=lr, 
                              eval_metric='logloss', 
                              use_label_encoder=False,
                              random_state=42)
    model.fit(X_train, y_train)
    y_pred_proba = model.predict_proba(X_test)[:,1]
    auc = roc_auc_score(y_test, y_pred_proba)
    results.append((lr, auc))
    print(f"学习率 {lr:.2f}  → 测试集 AUC = {auc:.4f}")

# 3. 输出最佳结果
best_lr, best_auc = max(results, key=lambda x: x[1])
print(f"\n最佳学习率为 {best_lr}，对应 AUC = {best_auc:.4f}")
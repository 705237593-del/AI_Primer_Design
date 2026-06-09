import pandas as pd
import xgboost as xgb
from sklearn.model_selection import cross_val_score, StratifiedKFold

# 读取原始全部数据（因为我们用交叉验证，不手动划分）
df = pd.read_csv('primer_features.csv')
feature_cols = ['length', 'GC', 'Tm', 'tail_GC', 'homopolymer']
X = df[feature_cols]
y = df['Success']

# 使用5折交叉验证
model = xgb.XGBClassifier(n_estimators=50, max_depth=3,
                         learning_rate=0.1, eval_metric='logloss',
                         random_state=42)
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

scores = cross_val_score(model, X, y, cv=cv, scoring='roc_auc')
print("5次交叉验证的AUC值:", scores)
print(f"平均AUC: {scores.mean():.3f} (+/- {scores.std():.3f})")

# 如果是准确率
scores_acc = cross_val_score(model, X, y, cv=cv, scoring='accuracy')
print(f"\n5次交叉验证准确率: {scores_acc}")
print(f"平均准确率: {scores_acc.mean():.3f}")
import pandas as pd
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import joblib

# 准备数据（同 Day2）
df = pd.read_csv("primer_features.csv")
feature_cols = ['length', 'GC', 'Tm', 'tail_GC', 'homopolymer']
X = df[feature_cols].values
y = df['Success'].values

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42)

# 用最佳学习率训练（根据Day2结果选择，这里假设是0.1）
best_model = xgb.XGBClassifier(learning_rate=0.1, 
                               eval_metric='logloss',
                               use_label_encoder=False,
                               random_state=42)
best_model.fit(X_train, y_train)

# 保存模型和标准化器
joblib.dump(best_model, 'primer_scorer.pkl')
joblib.dump(scaler, 'scaler.pkl')
print("模型已保存为 primer_scorer.pkl")
print("标准化器已保存为 scaler.pkl")
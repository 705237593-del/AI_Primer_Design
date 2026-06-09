import joblib
import xgboost as xgb
from sklearn.metrics import accuracy_score

X_train, X_test, y_train, y_test = joblib.load('data_split.pkl')

# 创建XGBoost分类器
model = xgb.XGBClassifier(
    n_estimators=50,      # 树的数量，先小一点
    max_depth=3,
    learning_rate=0.1,
    eval_metric='logloss',
    random_state=42
)
model.fit(X_train, y_train)

# 预测
y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f"XGBoost准确率: {acc:.3f}")

# 预测概率
y_pred_proba = model.predict_proba(X_test)[:, 1]
print("\n测试集上每个样本的预测概率（正类）：")
for i, (true, prob) in enumerate(zip(y_test.values, y_pred_proba)):
    print(f"样本{i}: 真实={true}, 概率={prob:.3f}")
    joblib.dump(model, "primer_scorer.pkl")
print("\n模型已保存为 primer_scorer.pkl")
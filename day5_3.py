import joblib
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

X_train, X_test, y_train, y_test = joblib.load('data_split.pkl')

# 创建逻辑回归模型
lr = LogisticRegression(max_iter=1000)
lr.fit(X_train, y_train)

# 预测
y_pred = lr.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f"逻辑回归准确率: {acc:.3f}")

# 查看模型学习到的系数
feature_cols = ['length', 'GC', 'Tm', 'tail_GC', 'homopolymer']
print("\n各特征的权重（系数）：")
for col, coef in zip(feature_cols, lr.coef_[0]):
    print(f"{col}: {coef:.4f}")
# 正系数表示该特征值越大越倾向被判为正类（好引物）
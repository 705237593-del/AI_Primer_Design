import joblib
from sklearn.neighbors import KNeighborsClassifier

# 加载上一天切分好的数据
X_train, X_test, y_train, y_test = joblib.load('data_split.pkl')

# 创建KNN分类器（取近邻数=3）
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train, y_train)

# 预测测试集
y_pred = knn.predict(X_test)

# 计算准确率
from sklearn.metrics import accuracy_score
acc = accuracy_score(y_test, y_pred)
print(f"KNN准确率: {acc:.3f}")

# 查看预测概率（用于后续计算AUC）
y_pred_proba = knn.predict_proba(X_test)[:, 1]  # 取正类的概率
print("部分测试样本的预测概率：")
for i in range(min(5, len(y_test))):
    print(f"真实: {y_test.values[i]}, 预测概率: {y_pred_proba[i]:.3f}")
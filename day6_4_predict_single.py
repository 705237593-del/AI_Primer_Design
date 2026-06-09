import joblib
import numpy as np

# 1. 加载模型和标准化器
model = joblib.load("primer_scorer.pkl")
scaler = joblib.load("scaler.pkl")

# 2. 模拟一条新引物的特征
# 顺序必须与训练时一致: [length, GC, Tm, tail_GC, homopolymer]
# 这里模拟一条典型的好引物: 20bp, GC 50%, Tm 58℃, 3'端有2个G/C, 无连续4个相同碱基
good_primer_features = np.array([[20, 50, 58, 2, 0]])

# 标准化
good_scaled = scaler.transform(good_primer_features)

# 预测成功的概率
proba = model.predict_proba(good_scaled)[0, 1]
print(f"特征: length=20, GC=50%, Tm=58, tail_GC=2, homopolymer=0")
print(f"预测成功率: {proba:.4f}")

# 再模拟一条“差”引物：22bp, GC 72%, Tm 68℃, 3'端无GC, 有GGGG
bad_primer_features = np.array([[22, 72, 68, 0, 1]])
bad_scaled = scaler.transform(bad_primer_features)
bad_proba = model.predict_proba(bad_scaled)[0, 1]
print(f"\n特征: length=22, GC=72%, Tm=68, tail_GC=0, homopolymer=1")
print(f"预测成功率: {bad_proba:.4f}")
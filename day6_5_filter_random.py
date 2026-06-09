import pandas as pd
import numpy as np
import joblib
from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction, MeltingTemp as mt

# 加载模型和标准化器
model = joblib.load("primer_scorer.pkl")
scaler = joblib.load("scaler.pkl")

# 快速特征提取函数（复用第4周写的，这里直接写入）
def extract_single_features(seq_str):
    seq = Seq(seq_str)
    length = len(seq)
    gc = gc_fraction(seq)
    tm = mt.Tm_Wallace(seq)
    tail_gc = seq_str[-5:].count("G") + seq_str[-5:].count("C")
    has_run = 1 if "GGGG" in seq_str or "CCCC" in seq_str else 0
    return [length, gc, tm, tail_gc, has_run]

# 1. 生成100条随机20bp序列
np.random.seed(0)
bases = ['A','T','C','G']
random_seqs = [''.join(np.random.choice(bases, 20)) for _ in range(100)]

# 2. 提取特征并预测
features = [extract_single_features(s) for s in random_seqs]
X_random = np.array(features)
X_random_scaled = scaler.transform(X_random)
scores = model.predict_proba(X_random_scaled)[:, 1]

# 3. 按分数排序，取TOP5
top_idx = np.argsort(scores)[-5:][::-1]
print("AI评分最高的5条随机序列：")
for rank, idx in enumerate(top_idx, 1):
    seq = random_seqs[idx]
    f = features[idx]
    print(f"{rank}. {seq}  评分={scores[idx]:.3f} "
          f"[length={f[0]}, GC={f[1]:.1f}%, Tm={f[2]:.1f}, tail_GC={f[3]}, poly={f[4]}]")
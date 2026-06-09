import primer3
from Bio import SeqIO
from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction, MeltingTemp as mt
import joblib
import numpy as np

# 特征提取函数（与之前一致）
def extract_single_features(seq_str):
    seq = Seq(seq_str)
    length = len(seq)
    gc = gc_fraction(seq) * 100
    tm = mt.Tm_Wallace(seq)
    tail_gc = seq_str[-5:].count("G") + seq_str[-5:].count("C")
    has_run = 1 if "GGGG" in seq_str or "CCCC" in seq_str else 0
    return [length, gc, tm, tail_gc, has_run]

# 加载模型和标准化器
model = joblib.load("primer_scorer.pkl")
scaler = joblib.load("scaler.pkl")

# 读取模板并设计引物（同Day4）
record = next(SeqIO.parse("template.fasta", "fasta"))
seq = str(record.seq)
params = {
    'PRIMER_OPT_SIZE': 20, 'PRIMER_MIN_SIZE': 18, 'PRIMER_MAX_SIZE': 24,
    'PRIMER_NUM_RETURN': 5, 'PRIMER_MIN_TM': 55.0, 'PRIMER_MAX_TM': 65.0,
    'PRIMER_PRODUCT_SIZE_RANGE': [[100, 200]],
}
results = primer3.design_primers(
    {'SEQUENCE_ID': record.id, 'SEQUENCE_TEMPLATE': seq}, params)

num_pairs = results['PRIMER_PAIR_NUM_RETURNED']
scored = []
for i in range(num_pairs):
    f_seq = results[f'PRIMER_LEFT_{i}_SEQUENCE']
    r_seq = results[f'PRIMER_RIGHT_{i}_SEQUENCE']
    # 提取正向引物特征
    feats = extract_single_features(f_seq)
    feats_scaled = scaler.transform([feats])
    score = model.predict_proba(feats_scaled)[0, 1]  # 正类概率
    scored.append({
        'pair_id': i,
        'forward': f_seq,
        'reverse': r_seq,
        'score': score
    })

# 显示打分结果
print("AI打分结果（按原始顺序）:")
for s in scored:
    print(f"Pair {s['pair_id']}: F={s['forward']}  R={s['reverse']}  得分={s['score']:.3f}")
    import joblib
joblib.dump(scored, "scored_primers.pkl")
print(f"已保存 {len(scored)} 条候选引物到 scored_primers.pkl")
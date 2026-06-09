import primer3
import pandas as pd
import numpy as np
import joblib
from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction, MeltingTemp as mt

# ---------- 特征提取函数 ----------
def extract_single_features(seq_str):
    seq = Seq(seq_str)
    length = len(seq)
    gc = gc_fraction(seq)
    tm = mt.Tm_Wallace(seq)
    tail_gc = seq_str[-5:].count("G") + seq_str[-5:].count("C")
    has_run = 1 if "GGGG" in seq_str or "CCCC" in seq_str else 0
    return [length, gc, tm, tail_gc, has_run]

# ---------- 加载模型 ----------
model = joblib.load("primer_scorer.pkl")
scaler = joblib.load("scaler.pkl")

# ---------- 增强版函数：同时返回AI分数和Primer3罚分 ----------
def design_and_compare(template_seq):
    # 输入检查
    if not template_seq or len(template_seq) < 50:
        print("错误：模板序列长度不足（至少需要50bp）")
        return pd.DataFrame()
    template_seq = template_seq.replace(" ", "").replace("\n", "").upper()
    if not set(template_seq).issubset({'A','T','C','G'}):
        print("错误：序列包含非ATCG字符")
        return pd.DataFrame()

    try:
        primers = primer3.design_primers(
            {
                'SEQUENCE_ID': 'target',
                'SEQUENCE_TEMPLATE': template_seq
            },
            {
                'PRIMER_OPT_SIZE': 20,
                'PRIMER_MIN_SIZE': 18,
                'PRIMER_MAX_SIZE': 24,
                'PRIMER_NUM_RETURN': 10,
                'PRIMER_PRODUCT_SIZE_RANGE': [[80, 200]]
            }
        )
    except Exception as e:
        print(f"Primer3调用错误：{e}")
        return pd.DataFrame()

    # 解析引物对和罚分
    pair_count = primers.get('PRIMER_PAIR_NUM_RETURNED', 0)
    candidates = []
    for i in range(pair_count):
        left = primers.get(f'PRIMER_LEFT_{i}_SEQUENCE', '')
        right = primers.get(f'PRIMER_RIGHT_{i}_SEQUENCE', '')
        penalty = primers.get(f'PRIMER_PAIR_{i}_PENALTY', None)
        if left and right:
            candidates.append((left, right, penalty))

    if not candidates:
        print("未找到合适引物。")
        return pd.DataFrame()

    # 提取特征并AI打分
    features_list = [extract_single_features(pair[0]) for pair in candidates]
    X_new = np.array(features_list)
    X_scaled = scaler.transform(X_new)
    scores = model.predict_proba(X_scaled)[:, 1]

    # 构建DataFrame
    data = {
        'Forward': [c[0] for c in candidates],
        'Reverse': [c[1] for c in candidates],
        'Primer3_Penalty': [c[2] for c in candidates],
        'AI_Score': np.round(scores, 4)
    }
    df = pd.DataFrame(data)

    # 两种排序
    df_p3_sorted = df.sort_values('Primer3_Penalty', ascending=True).reset_index(drop=True)
    df_ai_sorted = df.sort_values('AI_Score', ascending=False).reset_index(drop=True)

    print("="*60)
    print("Primer3 内置排名（Penalty越小越好）：")
    print(df_p3_sorted[['Forward','Reverse','Primer3_Penalty']].head(5).to_string(index=False))

    print("\n" + "="*60)
    print("AI 模型排名（Score越高越好）：")
    print(df_ai_sorted[['Forward','Reverse','AI_Score']].head(5).to_string(index=False))

    # 可选：计算排名重叠度
    top3_p3 = set(df_p3_sorted['Forward'].head(3))
    top3_ai = set(df_ai_sorted['Forward'].head(3))
    overlap = top3_p3.intersection(top3_ai)
    print(f"\n前3名重叠个数: {len(overlap)} / 3")

    return df

# ---------- 测试 ----------
if __name__ == "__main__":
    test_seq = ( "TGGACCTGGCTGGCCGCGACCCCGCCACCGCCCATAAGGCTAACCGTGAAAAG"
                "ATGACCCAGATCATGTTTGAGACCTTCAACACCCCAGCCATGTACGTTGCTATCCAGGCTGTGC"
                "ATCCCTGTACGCCTCTGGCCGTACCACTGGCATCGTGATGGACTCCGGTGACGGGGTCCACG"
                "ACACCTGCCCCATCTACGAGGGGTATGCCCTCCCCCATGCCATCCTGCGTCTGGACCTGGCTGG"
                "CCGCGACCCCGCCACCGCCCATAAGGCTAACCGTGAAAAGATGACCCAGATCATGTTTGAGACC"
                "TTCAACACCCCAGCCATGTACGTTGCTATCCAGGCTGTGCTATCCCTGTACGCCTCTGGCCGT"
                "ACCACTGGCATCGTGATGGACTCCGGTGACGGGGTCCACGACACCTGCCCCATCTACGAGGGT"
                "ATGCCCTCCCCCATGCCATCCTGCGTCTGGACCTGGCTGGCCGCGACCCCGCCACCGCCCATAA"
                "GGCTAACCGTGAAAAGATGACCCAGATCATGTTTGAGACCTTCAACACCCCAGCCATGTACGTT"
                "GCTATCCAGGCTGTGCTATCCCTGTACGCCTCTGGCCGTACCACTGGCATCGTGATGGACTCC"
                "GGTGACGGGGTCCACGACACCTGCCCCATCTACGAGGGGTATGCCCTCCCCCATGCCATCCTG"
    )
    print("测试序列长度:", len(test_seq))
    result = design_and_compare(test_seq)

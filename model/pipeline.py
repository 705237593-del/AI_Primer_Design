import primer3
import pandas as pd
import joblib
import numpy as np
from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction, MeltingTemp as mt

# 加载模型和标准化器
model = joblib.load(r"d:\AI_Primer_Design\model\primer_scorer.pkl")
scaler = joblib.load(r"d:\AI_Primer_Design\model\scaler.pkl")

def extract_single_features(seq_str):
    seq = Seq(seq_str)
    length = len(seq)
    gc = gc_fraction(seq)
    tm = mt.Tm_Wallace(seq)
    tail_gc = seq_str[-5:].count("G") + seq_str[-5:].count("C")
    has_run = 1 if "GGGG" in seq_str or "CCCC" in seq_str else 0
    return [length, gc, tm, tail_gc, has_run]

def design_and_score(template_seq, num_return=5):
    """
    输入模板序列，返回包含Top5引物对的DataFrame。
    """
    # 调用primer3生成候选引物
    try:
        results = primer3.design_primers(
            {'SEQUENCE_ID': 'input', 'SEQUENCE_TEMPLATE': template_seq},
            {'PRIMER_OPT_SIZE': 20, 'PRIMER_MIN_SIZE': 18, 'PRIMER_MAX_SIZE': 24,
             'PRIMER_NUM_RETURN': 10}
        )
    except Exception as e:
        return pd.DataFrame({"错误": [f"Primer3设计失败: {str(e)}"]})
    
    if results['PRIMER_PAIR_NUM_RETURNED'] == 0:
        return pd.DataFrame({"信息": ["未能找到符合条件的引物，请调整参数或更换序列。"]})
    
    # 解析引物对
    pairs = []
    for i in range(results['PRIMER_PAIR_NUM_RETURNED']):
        left = results[f'PRIMER_LEFT_{i}_SEQUENCE']
        right = results[f'PRIMER_RIGHT_{i}_SEQUENCE']
        pairs.append((left, right))
    
    # 对正向引物提取特征并打分（同时可以考虑反向，这里简化只用正向评分）
    scored = []
    for left, right in pairs:
        feats = extract_single_features(left)
        feats_scaled = scaler.transform([feats])
        proba = model.predict_proba(feats_scaled)[0, 1]
        scored.append((proba, left, right))
    
    # 按得分降序排序，取Top N
    scored.sort(reverse=True, key=lambda x: x[0])
    top = scored[:num_return]
    
    df = pd.DataFrame({
        "排名": range(1, len(top)+1),
        "正向引物 (F)": [x[1] for x in top],
        "反向引物 (R)": [x[2] for x in top],
        "AI评分": [round(x[0], 3) for x in top]
    })
    return df
if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        seq = sys.argv[1]
    else:
        seq = input("请输入模板序列（至少50bp，直接回车使用示例）：").strip()
        if not seq:
            seq = "AAGAAGAAGATGAAGATGAAGGTGAAGGTATTCCTCCGACCCGCTTATTCGATGGTACGCTTCTTTTCTCTCTCTCAATCTCTCTCTCGCTTCGCTTCTCTTCCCTCTTTCTTCTTCTTCTTCGTCGAGCTTTCGCTTCTTCTTCTTCGACGAGC" \
            "ATGGCTGAAGATGGTCGTCCG"
    result = design_and_score(seq)
    print(result)
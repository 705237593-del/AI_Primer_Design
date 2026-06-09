import primer3
import pandas as pd
import numpy as np
import joblib
from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction, MeltingTemp as mt, gc_fraction

# ---------- 特征提取函数（复用） ----------
def extract_single_features(seq_str):
    seq = Seq(seq_str)
    length = len(seq)
    gc = gc_fraction(seq) * 100
    tm = mt.Tm_Wallace(seq)
    tail_gc = seq_str[-5:].count("G") + seq_str[-5:].count("C")
    has_run = 1 if "GGGG" in seq_str or "CCCC" in seq_str else 0
    return [length, gc, tm, tail_gc, has_run]

# ---------- 加载模型和标准化器 ----------
model = joblib.load("primer_scorer.pkl")
scaler = joblib.load("scaler.pkl")
def design_and_score(template_seq):
    # 输入检查
    if not template_seq or len(template_seq) < 50:
        print("错误：模板序列长度不足（至少需要50bp）")
        return pd.DataFrame()
    
    # 去除空格、换行并转为大写
    template_seq = template_seq.replace(" ", "").replace("\n", "").upper()
    
    # 检查非法字符
    allowed = {'A','T','C','G'}
    if not set(template_seq).issubset(allowed):
        print("错误：序列包含非ATCG字符，请检查输入。")
        return pd.DataFrame()

    try:
        # ---- 原来的 Primer3 调用和后续代码 ----
        primers = primer3.design_primers(...)
        # ... 解析、打分、排序 ...
    except Exception as e:
        print(f"运行时出现错误：{e}")
        return pd.DataFrame()
# ---------- 核心函数 ----------
def design_and_score(template_seq):
    # 1. 用 primer3 生成候选引物（返回最多10对）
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
            'PRIMER_PRODUCT_SIZE_RANGE': [[80, 200]]  # 产物长度范围
        }
    )

    # 2. 解析结果，提取引物对
    candidate_pairs = []
    pair_count = primers.get('PRIMER_PAIR_NUM_RETURNED', 0)
    for i in range(pair_count):
        left = primers.get(f'PRIMER_LEFT_{i}_SEQUENCE', '')
        right = primers.get(f'PRIMER_RIGHT_{i}_SEQUENCE', '')
        if left and right:
            candidate_pairs.append((left, right))

    if not candidate_pairs:
        print("Primer3 未找到合适的引物。")
        return pd.DataFrame()

    # 3. 提取特征（仅对正向引物，也可加上反向取平均）
    features_list = []
    for left, right in candidate_pairs:
        feat = extract_single_features(left)
        # 这里也可以加上反向引物特征，为简单起见先用正向
        features_list.append(feat)

    X_new = np.array(features_list)
    X_scaled = scaler.transform(X_new)

    # 4. AI 打分
    scores = model.predict_proba(X_scaled)[:, 1]  # 取类别1的概率

    # 5. 构建结果 DataFrame 并排序
    results = []
    for idx, ((left, right), score) in enumerate(zip(candidate_pairs, scores)):
        results.append({
            'Rank': 0,
            'Forward': left,
            'Reverse': right,
            'AI_Score': round(score, 4)
        })

    df = pd.DataFrame(results)
    df.sort_values('AI_Score', ascending=False, inplace=True)
    df['Rank'] = range(1, len(df) + 1)
    return df

# ---------- 测试 ----------
if __name__ == "__main__":
    # 测试序列（一段真实的植物基因片段，这里用随机符合ATCG的字符串代替）
    test_seq = ("ATGGCTTCGTACGTACGTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCT"
                "AGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCT"
                "AGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCT")
    print("输入序列长度:", len(test_seq))
    result_df = design_and_score(test_seq)
    print("\nAI 推荐引物对：")
    print(result_df.to_string(index=False))
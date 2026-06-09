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
    gc = gc_fraction(seq) * 100
    tm = mt.Tm_Wallace(seq)
    tail_gc = seq_str[-5:].count("G") + seq_str[-5:].count("C")
    has_run = 1 if "GGGG" in seq_str or "CCCC" in seq_str else 0
    return [length, gc, tm, tail_gc, has_run]

# ---------- 加载模型和标准化器 ----------
model = joblib.load("primer_scorer.pkl")
scaler = joblib.load("scaler.pkl")

# ---------- 增强版核心函数 ----------
def design_and_score(template_seq):
    # ===== 输入检查 =====
    if not template_seq or len(template_seq) < 50:
        print("错误：模板序列长度不足（至少需要50bp）")
        return pd.DataFrame()

    # 去除空格、换行并转为大写
    template_seq = template_seq.replace(" ", "").replace("\n", "").upper()

    # 检查非法字符
    allowed = {'A', 'T', 'C', 'G'}
    if not set(template_seq).issubset(allowed):
        print("错误：序列包含非ATCG字符，请检查输入。")
        return pd.DataFrame()

    try:
        # 2. 用 primer3 生成候选引物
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

        # 3. 解析结果，提取引物对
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

        # 4. 提取特征并打分
        features_list = [extract_single_features(left) for left, right in candidate_pairs]
        X_new = np.array(features_list)
        X_scaled = scaler.transform(X_new)
        scores = model.predict_proba(X_scaled)[:, 1]

        # 5. 构建结果表
        results = []
        for (left, right), score in zip(candidate_pairs, scores):
            results.append({
                'Forward': left,
                'Reverse': right,
                'AI_Score': round(score, 4)
            })

        df = pd.DataFrame(results)
        df.sort_values('AI_Score', ascending=False, inplace=True)
        df['Rank'] = range(1, len(df) + 1)
        return df

    except Exception as e:
        print(f"运行时出现错误：{e}")
        return pd.DataFrame()

# ========== 测试用例 ==========
if __name__ == "__main__":
    # 测试1：空字符串
    print("=" * 50)
    print("测试1：空序列")
    res = design_and_score("")
    print("返回行数:", len(res))

    # 测试2：长度不足（30bp）
    print("\n" + "=" * 50)
    print("测试2：长度不足（30bp）")
    res = design_and_score("ATCG" * 7 + "AT")   # 30bp
    print("返回行数:", len(res))

    # 测试3：含非法字符 N
    print("\n" + "=" * 50)
    print("测试3：含非法字符 N")
    res = design_and_score("ATCGNNNNATCG" * 10)
    print("返回行数:", len(res))

    # 测试4：正常序列（长度100bp）
    print("\n" + "=" * 50)
    print("测试4：正常序列（100bp）")
    normal_seq = "ATGGCTTCGTACGTACGTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAG"
    res = design_and_score(normal_seq)
    print(f"返回行数: {len(res)}")
    if len(res) > 0:
        print(res.head(5).to_string(index=False))
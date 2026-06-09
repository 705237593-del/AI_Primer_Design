import primer3
import pandas as pd
import numpy as np
import joblib
import os
import warnings
from feature_utils import extract_single_features

# ---------- 加载模型和标准化器 ----------
current_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(current_dir, "primer_scorer.pkl")
scaler_path = os.path.join(current_dir, "scaler.pkl")

if not os.path.exists(model_path):
    raise FileNotFoundError(f"模型文件不存在: {model_path}")

model = joblib.load(model_path)

# 加载 scaler（可选）
scaler = None
if os.path.exists(scaler_path):
    scaler = joblib.load(scaler_path)
    print("已加载标准化器 scaler.pkl")
else:
    warnings.warn(f"未找到 scaler.pkl（{scaler_path}），将不进行特征标准化。如果模型训练时未使用标准化，可忽略此警告。")

def design_and_score(template_seq):
    """
    输入：模板序列（字符串，仅包含ATCG）
    输出：包含 Rank, Forward, Reverse, AI_Score 的 DataFrame（按AI_Score降序）
    """
    # 输入检查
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
        # 1. 用 primer3 生成候选引物（最多10对）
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
        
        # 2. 解析引物对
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
        
        # 3. 提取特征
        features_list = [extract_single_features(seq) for seq, _ in candidate_pairs]
        X_new = np.array(features_list)
        
        # 如果提供了 scaler，则进行标准化；否则直接使用原始特征
        if scaler is not None:
            X_processed = scaler.transform(X_new)
        else:
            X_processed = X_new
        
        # 4. AI 打分（假设 model 是 XGBoost 分类器，输出正类概率）
        # 如果 model 不支持 predict_proba，则尝试 predict
        if hasattr(model, "predict_proba"):
            scores = model.predict_proba(X_processed)[:, 1]
        else:
            scores = model.predict(X_processed)   # 可能是直接输出分数或类别
        
        # 5. 构建结果并排序
        results = []
        for (left, right), score in zip(candidate_pairs, scores):
            results.append({
                'Forward': left,
                'Reverse': right,
                'AI_Score': round(score, 4)
            })
        
        df = pd.DataFrame(results)
        df.sort_values('AI_Score', ascending=False, inplace=True)
        df.insert(0, 'Rank', range(1, len(df) + 1))
        return df
    
    except Exception as e:
        print(f"运行时出现错误：{e}")
        return pd.DataFrame()
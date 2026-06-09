import pandas as pd
import random

def dummy_design_and_score(template_seq):
    """
    模拟版：接收模板序列，返回5对虚拟引物及得分。
    后期替换为真实的design_and_score函数。
    """
    if len(template_seq) < 20:
        return pd.DataFrame({"错误": ["序列长度必须至少20bp"]})
    
    results = []
    for i in range(5):
        # 随机生成引物，得分递减
        score = 0.95 - i * 0.1 + random.uniform(-0.05, 0.05)
        forward = template_seq[10:30] + str(i)  # 简化处理
        reverse = "".join(random.choices("ATCG", k=20))
        results.append({
            "排名": i+1,
            "正向引物 (F)": forward,
            "反向引物 (R)": reverse,
            "AI评分": round(score, 3)
        })
    df = pd.DataFrame(results)
    # 重要：Gradio的gr.Dataframe要求返回DataFrame
    return df

# 测试
if __name__ == "__main__":
    test_seq = "ATCG" * 20
    print(dummy_design_and_score(test_seq))
import gradio as gr
import pandas as pd
import random

# 复用昨天的模拟函数
def dummy_design_and_score(template_seq):
    if len(template_seq) < 20:
        return pd.DataFrame({"错误": ["序列长度必须至少20bp"]})
    results = []
    for i in range(5):
        score = 0.95 - i * 0.1 + random.uniform(-0.05, 0.05)
        forward = template_seq[10:30] + str(i)
        reverse = "".join(random.choices("ATCG", k=20))
        results.append({
            "排名": i+1,
            "正向引物 (F)": forward,
            "反向引物 (R)": reverse,
            "AI评分": round(score, 3)
        })
    return pd.DataFrame(results)

# 构建Gradio界面
iface = gr.Interface(
    fn=dummy_design_and_score,
    inputs=gr.Textbox(
        label="请输入模板DNA序列（仅包含A,T,C,G）",
        placeholder="例如：ATCGATCGATCG... 至少20bp",
        lines=5
    ),
    outputs=gr.Dataframe(
        label="AI推荐的Top5引物对",
        headers=["排名", "正向引物 (F)", "反向引物 (R)", "AI评分"]
    ),
    title="🧬 AI PCR引物设计助手",
    description="输入您的目标基因片段（模板序列），AI将为您筛选最可能成功的引物对。"
)

iface.launch()
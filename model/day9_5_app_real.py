import gradio as gr
import pandas as pd
from pipeline import design_and_score  # 导入你的真实函数

# 包装函数，加入参数控制（Tm范围等，可根据需要扩展）
def run_design(seq, min_tm=55, max_tm=65):
    # 如果后续扩展了参数，这里可以修改传递给primer3的参数
    # 目前版本先简单转发
    return design_and_score(seq)

# 创建更丰富的界面
with gr.Blocks(title="AI PCR引物设计助手") as demo:
    gr.Markdown("# 🧬 AI PCR引物设计助手")
    gr.Markdown("输入您要扩增的模板DNA序列（仅包含A、T、C、G），AI将自动生成并筛选最优引物对。")
    
    with gr.Row():
        seq_input = gr.Textbox(
            label="模板序列",
            placeholder="请粘贴至少50bp的DNA序列...",
            lines=6
        )
    
    # 可选参数（暂时只作为占位，以后可扩展）
    with gr.Row():
        min_tm_slider = gr.Slider(50, 60, value=55, step=0.5, label="最小Tm")
        max_tm_slider = gr.Slider(60, 70, value=65, step=0.5, label="最大Tm")
    
    submit_btn = gr.Button("开始设计引物", variant="primary")
    output_table = gr.Dataframe(
        label="AI推荐引物对（Top 5）",
        headers=["排名", "正向引物 (F)", "反向引物 (R)", "AI评分"]
    )
    
    # 绑定点击事件
    submit_btn.click(
        fn=run_design,
        inputs=[seq_input, min_tm_slider, max_tm_slider],  # 使用滑块参数
        outputs=output_table
    )
    
    gr.Markdown("---")
    gr.Markdown("⚠️ 所有引物均为AI初筛结果，仍需通过Primer-BLAST进行特异性验证。")

demo.launch(share=False)  # share=True会生成临时公网链接
import gradio as gr

def design_primer(template_seq):
    """
    占位函数：后续会接入 Primer3 + 模型打分
    目前只返回输入的序列长度和GC含量（示意）
    """
    if not template_seq:
        return "请输入模板序列"
    seq = template_seq.strip().upper()
    length = len(seq)
    g = seq.count('G')
    c = seq.count('C')
    gc = (g + c) / length * 100 if length > 0 else 0
    return f"序列长度: {length} bp\nGC含量: {gc:.1f}%\n\n（完整引物设计功能即将上线）"

# 构建界面
iface = gr.Interface(
    fn=design_primer,
    inputs=gr.Textbox(label="请输入模板DNA序列（仅ATCG）", lines=5),
    outputs=gr.Textbox(label="设计结果"),
    title="AI PCR 引物设计助手",
    description="输入基因序列，AI将为您推荐最优引物（当前为占位演示）"
)

if __name__ == "__main__":
    iface.launch()
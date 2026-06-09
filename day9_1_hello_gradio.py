import gradio as gr

# 最简单的函数：接收名字，返回问候语
def greet(name):
    return f"你好 {name}！ 欢迎使用AI引物设计助手。"

# 创建界面：输入是文本，输出也是文本
demo = gr.Interface(
    fn=greet,
    inputs=gr.Textbox(label="请输入你的名字"),
    outputs=gr.Textbox(label="问候语")
)

demo.launch()
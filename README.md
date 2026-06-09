# AI PCR 引物设计助手

## 简介
本项目使用机器学习模型（XGBoost）对 Primer3 生成的候选引物进行打分和排序，帮助筛选高成功率的 PCR 引物对。

## 功能
- 输入模板 DNA 序列，自动调用 Primer3 生成候选引物
- 通过训练好的 XGBoost 模型预测引物有效性
- 输出 Top5 最优引物对，并展示关键参数（GC%、Tm 等）
- 提供基于 Gradio 的交互式 Web 界面

## 环境配置
建议使用 Anaconda 创建虚拟环境：
```bash
conda create -n pcr_ai python=3.14
conda activate pcr_ai
pip install -r requirements.txt
from primer_design import design_and_score

if __name__ == "__main__":
    print("=" * 60)
    print("       AI PCR 引物设计助手")
    print("=" * 60)
    # 你可以在这里换成你想测试的序列
    seq = input("请输入模板序列（或直接回车使用示例序列）：")
    if not seq.strip():
        # 默认示例序列
        seq = ("ATGGCTTCGTACGTACGTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCT"
               "AGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCT"
               "AGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCT")
        print("使用内置示例序列，长度:", len(seq))
    
    result = design_and_score(seq)
    if len(result) > 0:
        print("\nAI 推荐的引物对 (Top 5):")
        print(result.head(5).to_string(index=False))
    else:
        print("未能生成引物，请检查输入。")

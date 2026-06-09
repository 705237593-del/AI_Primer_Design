from Bio.Seq import Seq

def self_comp_score(seq_str):
    """
    简单评估自身互补性：将序列与其反向互补序列对齐，
    统计从第一个位置开始最大连续匹配碱基数。
    """
    seq = Seq(seq_str)
    rev_comp = str(seq.reverse_complement())  # 反向互补序列
    max_run = 0
    current_run = 0
    # 逐位比较原序列和反向互补序列
    for i, base in enumerate(seq_str):
        if i < len(rev_comp) and base == rev_comp[i]:
            current_run += 1
            if current_run > max_run:
                max_run = current_run
        else:
            current_run = 0
    return max_run

# 测试
if __name__ == "__main__":
    test1 = "ATCG"
    test2 = "GGCC"
    test3 = "ATCGATCG"
    print(f"{test1} 自身互补分数: {self_comp_score(test1)}")
    print(f"{test2} 自身互补分数: {self_comp_score(test2)}")
    print(f"{test3} 自身互补分数: {self_comp_score(test3)}")
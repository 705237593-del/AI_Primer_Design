from Bio.SeqUtils import gc_fraction, MeltingTemp as mt
from Bio.Seq import Seq

def extract_single_features(seq_str):
    """从一条引物序列中提取5个基础特征"""
    seq = Seq(seq_str)                     # 转成BioPython序列对象
    length = len(seq)                      # 长度
    gc = gc_fraction(seq)                  # GC百分比
    tm = mt.Tm_Wallace(seq)                # Wallace公式计算Tm
    # 3'端5个碱基的GC个数（增强末端稳定性）
    tail_gc = seq[-5:].count("G") + seq[-5:].count("C")
    # 是否有连续4个以上的相同碱基（如GGGG或CCCC，容易导致错配）
    has_homopolymer = 1 if "GGGG" in seq_str or "CCCC" in seq_str else 0
    return length, gc, tm, tail_gc, has_homopolymer

# 马上测试一下
if __name__ == "__main__":
    # 一条示例序列
    test_seq = "ATCGATCGATCGATCGATCG"
    features = extract_single_features(test_seq)
    print("测试序列:", test_seq)
    print("提取的特征 (长度, GC%, Tm, tail_GC, homopolymer):")
    print(features)
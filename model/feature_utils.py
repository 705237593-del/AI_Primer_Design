from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction, MeltingTemp as mt

def extract_single_features(seq_str):
    """
    提取单条引物序列的特征。
    返回列表: [length, GC%, Tm, tail_GC_count, has_homopolymer_run]
    """
    seq = Seq(seq_str)
    length = len(seq)
    gc = gc_fraction(seq)
    tm = mt.Tm_Wallace(seq)
    # 3' 末端 5 个碱基中 G 和 C 的数量
    tail_gc = seq_str[-5:].count("G") + seq_str[-5:].count("C")
    # 是否含有 GGGG 或 CCCC 连续片段
    has_run = 1 if "GGGG" in seq_str or "CCCC" in seq_str else 0
    return [length, gc, tm, tail_gc, has_run]
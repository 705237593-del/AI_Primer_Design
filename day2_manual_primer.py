from Bio.SeqUtils import gc_fraction, MeltingTemp as mt
from Bio.Seq import Seq

# 读入模板
template = ("ATCGGCTAAATGCGTATCGTACGATCGATCGATCGATCGGCGTTGCCTAGCTAG"
            "CTAGCTAGCATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCG"
            "GCGCGCGCGATCGATCGTACGATCGATCGATCGATCGATCGATCGATCGATCG"
            "ATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCG")

# 假设我们“看中”了第10~29个碱基做正向引物（18 bp）
fwd_start = 120
fwd_seq = template[fwd_start:fwd_start+18]  # 取18个碱基

# 假设在160~179找到反向引物的结合位置（取反向互补）
rev_start = 190
rev_seq_raw = template[rev_start:rev_start+18]
rev_seq = str(Seq(rev_seq_raw).reverse_complement())

# 打印候选引物
print("正向引物序列:", fwd_seq)
print("反向引物序列:", rev_seq)

# 验证规则
def check_primer(seq, name):
    s = Seq(seq)
    print(f"\n{name}")
    print("  长度:", len(seq))
    print("  GC%:", round(gc_fraction(s), 1))
    print("  Tm:", round(mt.Tm_Wallace(s), 1))
    # 3'末端最后一个碱基
    print("  3'末端碱基:", seq[-1])
    # 简单检查连续4个G或C
    if "GGGG" in seq or "CCCC" in seq:
        print("  ⚠️ 包含连续4个G/C，可能有二级结构风险")

check_primer(fwd_seq, "正向引物")
check_primer(rev_seq, "反向引物")
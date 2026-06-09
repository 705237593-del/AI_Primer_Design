from Bio import SeqIO
from Bio.SeqUtils import gc_fraction   # 改用这个
from Bio.SeqUtils import MeltingTemp as mt
from Bio.Seq import Seq

filename = "example.fasta"  # 确保这个文件在项目文件夹里

for record in SeqIO.parse(filename, "fasta"):
    seq = record.seq
    # 计算GC含量（乘以100变成百分比）
    gc_percent = gc_fraction(seq) * 100
    # 计算Tm（最近邻法）
    tm_value = mt.Tm_NN(seq)

    print("=" * 40)
    print("序列ID:", record.id)
    print("长度:", len(seq))
    print(f"GC含量: {gc_percent:.2f}%")
    print(f"Tm (NN): {tm_value:.2f}℃")
    print("前30个碱基:", seq[:30])
import random
from Bio import SeqIO
from Bio.Seq import Seq          # ← 新加
import pandas as pd

# ---------- 读取模板 ----------
template = ""
fasta_path = "template.fasta"
try:
    for record in SeqIO.parse(fasta_path, "fasta"):
        template = str(record.seq)
        break
except:
    # 如果没有FASTA文件，用一段默认序列
    template = ("ATCGGCTAAATGCGTATCGTACGATCGATCGATCGATCGGCGTTGCCTAGCTAG"
                "CTAGCTAGCATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCG"
                "GCGCGCGCGATCGATCGTACGATCGATCGATCGATCGATCGATCGATCGATCG"
                "ATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCG")

print(f"模板长度: {len(template)} bp")

negative_pairs = []
num_neg = 30  # 生成30条负样本

for i in range(num_neg):
    fwd_len = random.randint(18, 24)
    rev_len = random.randint(18, 24)
    fwd_start = random.randint(0, len(template) - fwd_len - 1)
    rev_start = random.randint(0, len(template) - rev_len - 1)

    fwd_seq = template[fwd_start:fwd_start + fwd_len]
    rev_seq_raw = template[rev_start:rev_start + rev_len]
    rev_seq = str(Seq(rev_seq_raw).reverse_complement())   # 现在 Seq 可以用了

    negative_pairs.append({
        "Gene": "random",
        "Forward_Seq": fwd_seq,
        "Reverse_Seq": rev_seq,
        "Success": 0
    })

df_neg = pd.DataFrame(negative_pairs)
df_neg.to_csv("negative_primers.csv", index=False)
print(f"已生成 {len(df_neg)} 条负样本，保存至 negative_primers.csv")
print("前3条负样本预览：")
print(df_neg.head(3).to_string())
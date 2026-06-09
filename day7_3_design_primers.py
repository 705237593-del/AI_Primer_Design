import primer3
from Bio import SeqIO

# 读取模板
record = next(SeqIO.parse("template.fasta", "fasta"))
seq = str(record.seq)

# 设置设计参数
params = {
    'PRIMER_OPT_SIZE': 20,        # 最优长度
    'PRIMER_MIN_SIZE': 18,
    'PRIMER_MAX_SIZE': 24,
    'PRIMER_NUM_RETURN': 5,       # 返回5对
    'PRIMER_MIN_TM': 55.0,
    'PRIMER_MAX_TM': 65.0,
    'PRIMER_PRODUCT_SIZE_RANGE': [[100, 200]],  # 产物长度范围
}

results = primer3.design_primers(
    {'SEQUENCE_ID': record.id, 'SEQUENCE_TEMPLATE': seq},
    params
)

# 打印返回的引物对数量
num_pairs = results['PRIMER_PAIR_NUM_RETURNED']
print(f"成功设计 {num_pairs} 对引物")

# 查看第一对引物的详细信息
print("\n第一对引物详情:")
for key in sorted(results.keys()):
    if '0' in key and ('LEFT' in key or 'RIGHT' in key):
        print(f"  {key}: {results[key]}")
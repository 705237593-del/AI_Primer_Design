import primer3
from Bio import SeqIO

# 读取模板并运行设计（复用Day3的代码）
record = next(SeqIO.parse("template.fasta", "fasta"))
seq = str(record.seq)

params = {
    'PRIMER_OPT_SIZE': 20,
    'PRIMER_MIN_SIZE': 18,
    'PRIMER_MAX_SIZE': 24,
    'PRIMER_NUM_RETURN': 5,
    'PRIMER_MIN_TM': 55.0,
    'PRIMER_MAX_TM': 65.0,
    'PRIMER_PRODUCT_SIZE_RANGE': [[100, 200]],
}

results = primer3.design_primers(
    {'SEQUENCE_ID': record.id, 'SEQUENCE_TEMPLATE': seq},
    params
)

num_pairs = results['PRIMER_PAIR_NUM_RETURNED']
candidates = []
for i in range(num_pairs):
    left_seq = results[f'PRIMER_LEFT_{i}_SEQUENCE']
    right_seq = results[f'PRIMER_RIGHT_{i}_SEQUENCE']
    left_tm = results[f'PRIMER_LEFT_{i}_TM']
    right_tm = results[f'PRIMER_RIGHT_{i}_TM']
    candidates.append({
        'pair_id': i,
        'forward': left_seq,
        'reverse': right_seq,
        'forward_tm': left_tm,
        'reverse_tm': right_tm
    })

# 打印所有候选
for c in candidates:
    print(f"Pair {c['pair_id']}: F={c['forward']} (Tm={c['forward_tm']:.1f})  R={c['reverse']} (Tm={c['reverse_tm']:.1f})")
# 导入 Day2 完善的 design_and_score 函数（或者直接复制进来）
from day8_2_test import design_and_score


test_sequences = {
    "ACTB_human": "GGGAGACCCAAGCTGGCTAGCGTTTAAACTTAAGCTTGGTACCGAGCTCGGATCCACTAGTAACGGCCGCCAGTGTGCTGGAATTCGCCCTTGAGCTGTTTGAGACCTTCAACACCCCAGCCATGTACGTTGCTATCCAGGCTGTGCTATCCCTGTACGCCTCTGGCCGTACCACTGGCATCGTGATGGACTCCGGTGACGGGGT",
    "UBQ10_arabidopsis": "AAGAAGAAGATGAAGATGAAGGTGAAGGTATTCCTCCGACCCGCTTATTCTTGATGGTACGCTTCTTTTCTCTCTCTCAATCTCTCTCTCGCTTCGCTTCTCTTCCCTCTTTCTTCTTCTTCTTCGTCGAGCTTTCGCTTCTTCTTCTTCGACGAGCTATGGCTGAAGATGGTCGTCCG",
    "random_test": "ATCG"*40   # 简单重复序列
}

for name, seq in test_sequences.items():
    print(f"\n{'='*50}")
    print(f"处理序列：{name}，长度：{len(seq)}")
    df = design_and_score(seq)
    if len(df) > 0:
        print(df.head(5).to_string(index=False))
    else:
        print("未找到合适引物。")
import primer3

seq = "GGGAGACCCAAGCTGGCTAGCGTTTAAACTTAAGCTTGGTACCGAGCTCGGATCCACTAGTAACGGCCGCCAGTGTGCTGGAATTCGCCCTTGAGCTGTTTGAGACCTTCAACACCCCAGCCATGTACGTTGCTATCCAGGCTGTGCTATCCCTGTACGCCTCTGGCCGTACCACTGGCATCGTGATGGACTCCGGTGACGGGGT"
try:
    results = primer3.design_primers(
        {'SEQUENCE_ID': 'test', 'SEQUENCE_TEMPLATE': seq},
        {
            'PRIMER_NUM_RETURN': 3,
            'PRIMER_PRODUCT_SIZE_RANGE': [[50, 100]],
        }
    )
    pair_count = results.get('PRIMER_PAIR_NUM_RETURNED', 0)
    print(f"获得 {pair_count} 对引物")
    
    for i in range(pair_count):
        left = results.get(f'PRIMER_LEFT_{i}_SEQUENCE', '')
        right = results.get(f'PRIMER_RIGHT_{i}_SEQUENCE', '')
        penalty = results.get(f'PRIMER_PAIR_{i}_PENALTY', None)
        print(f"引物{i+1}: {left} / {right}  Penalty={penalty}")
        
except Exception as e:
    print("Primer3 运行出错:", e)

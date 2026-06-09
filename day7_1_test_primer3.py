import primer3

test_seq = "ATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCG"
try:
    results = primer3.design_primers(
        {'SEQUENCE_ID': 'test', 'SEQUENCE_TEMPLATE': test_seq},
        {
            'PRIMER_NUM_RETURN': 3,
            'PRIMER_PRODUCT_SIZE_RANGE': [[50, 80]],   # 新增：适合短序列
        }
    )
    print("Primer3 运行成功！返回键数量:", len(results))
    print("返回键（部分）:", list(results.keys())[:10])
except Exception as e:
    print("出错啦:", e)
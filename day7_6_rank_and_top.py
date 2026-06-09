import joblib

# 加载 scored 列表（假设之前用 joblib.dump 保存过）
scored = joblib.load("scored_primers.pkl")

# 然后排序输出
scored_sorted = sorted(scored, key=lambda x: x['score'], reverse=True)
print("="*60)
print("🏆 AI 推荐引物 Top 5")
print("="*60)
for rank, s in enumerate(scored_sorted[:5], 1):
    print(f"第{rank}名 (得分: {s['score']:.4f})")
    print(f"  正向引物: {s['forward']}")
    print(f"  反向引物: {s['reverse']}")
    print("-"*40)
   

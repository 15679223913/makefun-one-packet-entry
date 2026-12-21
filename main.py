import os
sentence = "Sizzle the seasoning in hot sesame oil with garlic and chili crisp, toss in the noodles, and crown with a jammy egg for a glossy, fiery, restaurant-grade bowl."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(sentence)
print(len(sentence))

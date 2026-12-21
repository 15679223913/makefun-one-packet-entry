import os
sentence = "Sizzle the seasoning packet in hot sesame oil with garlic and chili crisp until fragrant, toss in the noodles, and crown with a jammy egg for a glossy, fiery, restaurant-grade bowl."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(sentence)
print(len(sentence))

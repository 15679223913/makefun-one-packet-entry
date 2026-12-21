import os
sentence = "Bloom the seasoning packet in hot sesame oil with minced garlic and chili crisp, then toss the noodles through it with a jammy six-minute egg for a glossy, nutty, restaurant-grade bowl."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(sentence)
print(len(sentence))

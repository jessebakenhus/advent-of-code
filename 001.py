counts = {}

with open("001.txt") as f:
    for line in f:
        if line.strip():
            num = int(line)
            counts[num] = counts.get(num, 0) + 1

top_3 = sorted(counts, key=counts.get, reverse=True)[:3]
low_3 = sorted(counts, key=counts.get)[:3]

print("Häufigste:", top_3, "Produkt:", top_3[0] * top_3[1] * top_3[2])
print("Wenigste: ", low_3, "Produkt:", low_3[0] * low_3[1] * low_3[2])

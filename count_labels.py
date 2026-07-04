from collections import Counter


labels = []  

with open("data.txt", "r") as f:
    for line in f:                         
        if line.strip():                  
            last_value = line.strip().split(",")[-1]  
            labels.append(last_value)       

counts = Counter(labels)

total = len(labels) 

print(f"{'Label':<10} {'Count':>8} {'Percent':>10}")
print("-" * 30)

for label, count in sorted(counts.items(), key=lambda x: int(float(x[0]))):
    percent = count / total * 100
    print(f"{label:<10} {count:>8} {percent:>9.1f}%")

print("-" * 30)
print(f"{'TOTAL':<10} {total:>8}")
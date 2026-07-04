import pandas as pd 
import os 

csv_file = "kddcup99_csv.csv"

df = pd.read_csv(csv_file, low_memory=False)

df["label"] = df["label"].astype(str).str.strip()

print(f"\nTotal samples: {len(df)}")
print(f"Total  unique labels: {df['label'].nunique}")

print("\nLabel distribution:")
print("-" * 40)

counts = df["label"].value_counts().sort_index()

for label, count in counts.items():
    percent = count / len(df) * 100
    print(f"{str(label):<20} {count:>} ({percent:6.2f}%)")
    
print("-" * 40)

print("\nCreating label files...")


for label, group in df.groupby("label"):
    filename = f"label_{label}.csv"
    if os .path.exists(filename):
        print(f"skipping{filename} (already exists)")
        continue
    
    group.to_csv(filename, index=False)
    
    print(f"Saved {filename} ({len(group)} rows)")
    
print("\nDone!")
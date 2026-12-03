import pandas as pd

# Import input_1.txt file as pandas
df = pd.read_csv("input_1.txt", sep=" ", header=None, names=["id"])

# Count frequency of each number using pandas value_counts()
frequencies = df["id"].value_counts()

# Retrieve top three numbers
top_3 = frequencies.head(3)

# Multiply the top 3 IDs
result = top_3.index.to_series().prod()

print("Part 1 result: ", result)

# --- Part two ---

# Use the same frequencies series but retrieve the least common IDs (tail)
bottom_3 = frequencies.tail(3)

# Multiply the bottom 3 IDs
result = bottom_3.index.to_series().prod()

print("Part 2 result: ", result)
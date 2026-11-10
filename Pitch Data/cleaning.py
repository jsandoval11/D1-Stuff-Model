from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

# Anchor to D1-Stuff-Model root directory
pitch_data_dir = Path(__file__).resolve().parent

test_data_path = pitch_data_dir / "combined_test_data.csv"
train_data_path = pitch_data_dir / "combined_train_data.csv"

print(f"Reading test data from: {test_data_path}")
test_data = pd.read_csv(test_data_path, low_memory=False)
train_data = pd.read_csv(train_data_path, low_memory=False)

# Call .tolist() with parentheses
print("Columns:", test_data.columns.tolist())

# Clean missing tracking values
subset_cols = [
    'batterHand', 'pitcherHand', 'pitchResult',
    'pitcher', 'pitcherId', 'HorzApprAngle', 'Extension',
    'VertApprAngle', 'IndVertBrk', 'HorzBrk', 'RelX',
    'RelZ', 'Vel', 'Spin', 'SpinDir'
]

test_cleaned = test_data.dropna(subset=subset_cols).copy()
train_cleaned = train_data.dropna(subset=subset_cols).copy()

print(f"Cleaned Test Shape:  {test_cleaned.shape}")
print(f"Cleaned Train Shape: {train_cleaned.shape}")


for i in range(len(test_cleaned)):
    for j in range(len(test_cleaned.columns)):
        if test_cleaned.columns[j] not in subset_cols or test_cleaned.columns[j] == "pitcherId":
            continue
        elif isinstance(test_cleaned.iloc[i, j], str):
            continue
        else:
            print(f"Row: {i}, Col: {test_cleaned.columns[j]}")
            print(type(test_cleaned.iloc[i, j]))



for i in range(len(train_cleaned)):
    for j in range(len(train_cleaned.columns)):
        if train_cleaned.columns[j] not in subset_cols or train_cleaned.columns[j] == "pitcherId":
            continue
        elif isinstance(train_cleaned.iloc[i, j], str):
            continue
        else:
            print(f"Row: {i}, Col: {train_cleaned.columns[j]}")
            print(type(train_cleaned.iloc[i, j]))


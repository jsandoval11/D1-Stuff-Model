import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt

test_data_path = Path("Pitch Data/combined_test_data.csv")
train_data_path = Path("Pitch Data/combined_train_data.csv")

test_data = pd.read_csv(test_data_path)
train_data = pd.read_csv(train_data_path)


print("Test data columns:", test_data.columns.tolist())
print("Train data columns:", train_data.columns.tolist())

print("Test data shape:", test_data.shape)
print("Train data shape:", train_data.shape)

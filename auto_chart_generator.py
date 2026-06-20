import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# File Path
file_path = "data.csv"  # CSV ya Excel file

# Load File
if file_path.endswith(".csv"):
    df = pd.read_csv(file_path)
elif file_path.endswith((".xlsx", ".xls")):
    df = pd.read_excel(file_path)
else:
    raise ValueError("Unsupported file format")

print("=" * 50)
print("DATASET SUMMARY")
print("=" * 50)
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")
print("\nColumns:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())

# Create output folder
output_dir = Path("charts")
output_dir.mkdir(exist_ok=True)

# Numeric Columns
numeric_cols = df.select_dtypes(include=["number"]).columns

# Categorical Columns
categorical_cols = df.select_dtypes(include=["object"]).columns

# ----------------------------
# Histogram for Numeric Columns
# ----------------------------
for col in numeric_cols:
    plt.figure(figsize=(8,5))
    sns.histplot(df[col].dropna(), kde=True)
    plt.title(f"Distribution of {col}")
    plt.tight_layout()
    plt.savefig(output_dir / f"{col}_histogram.png")
    plt.close()

# ----------------------------
# Bar Chart for Categories
# ----------------------------
for col in categorical_cols[:3]:
    plt.figure(figsize=(10,5))
    df[col].value_counts().head(10).plot(kind="bar")
    plt.title(f"Top Categories - {col}")
    plt.tight_layout()
    plt.savefig(output_dir / f"{col}_bar.png")
    plt.close()

# ----------------------------
# Correlation Heatmap
# ----------------------------
if len(numeric_cols) > 1:
    plt.figure(figsize=(10,8))
    sns.heatmap(df[numeric_cols].corr(),
                annot=True,
                cmap="coolwarm")
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(output_dir / "correlation_heatmap.png")
    plt.close()

# ----------------------------
# Insights
# ----------------------------
print("\nNUMERIC SUMMARY")
print(df.describe())

print("\nAnalysis Complete!")
print(f"Charts saved in: {output_dir}")
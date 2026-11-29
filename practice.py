import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("office_employee_productivity.csv")

print(df.head())

print("Dataset loaded successfully.")
print("Shape:", df.shape)

# Number of instances and features

number_of_instances = df.shape[0]
number_of_features = df.shape[1] - 1

print("Number of instances:", number_of_instances)
print("Number of features:", number_of_features)
print("Total columns:", df.shape[1])


target_variable = "productivity_level"

print("Target variable:", target_variable)

print("\nTarget classes:")
print(df[target_variable].dropna().unique())


# Identify numerical features

numerical_features = df.select_dtypes(
    include=["number"],
).columns.tolist()

# Remove target variable if present
if target_variable in numerical_features:
    numerical_features.remove(target_variable)

print("Numerical features:")

for feature in numerical_features:
    print("-", feature)

print("\nNumber of numerical features:", len(numerical_features))


categorical_features = df.select_dtypes(
    include=["object", "str", "category"]
).columns.tolist()

# Remove the target variable
if target_variable in categorical_features:
    categorical_features.remove(target_variable)

print("Categorical Features:")
print("=" * 30)

for feature in categorical_features:
    print(feature)

print("\nNumber of Categorical Features:", len(categorical_features))
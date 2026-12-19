import pandas as pd
import numpy as np

students = pd.read_csv(
    r"D:\B Tech\DS With Python\Pandas\Series\CSV\students.csv"
)

employees = pd.read_csv(
    r"D:\B Tech\DS With Python\Pandas\Series\CSV\employees.csv",index_col="department"
)

sales = pd.read_csv(
    r"D:\B Tech\DS With Python\Pandas\Series\CSV\sales.csv"
)

# print(students)
# print(employees)
# print(sales)


print("-" * 50)
print(students.head(4))
print("-" * 50)
print(employees.head(3))
print("-" * 50)
print(sales.head(5))
print("-" * 50)

print(students.dtypes)

# First five rows
print(students.head())

# First three rows
print(students.head(3))

# Last five rows
print(students.tail())

# Last three rows
print(students.tail(3))

# Number of rows and columns
print(students.shape)

# Total elements
print(students.size)

# Number of dimensions
print(students.ndim)

# Column names
print(students.columns)

# Row indexes
print(students.index)

# Data types
print(students.dtypes)

# Dataset information
students.info()

# Statistical summary
print(students.describe())

# Summary of all columns
print(students.describe(include="all"))

# Transpose
print(students.T)

# Memory usage
print(students.memory_usage())

# Random 3 records
print(students.sample(3))

print("=" * 60)
print("SERIES OPERATIONS")
print("=" * 60)

# Extract Series
name = students["name"]
cgpa = students["cgpa"]
city = students["city"]

# Series attributes
print(name.values)
print(name.index)
print(name.dtype)
print(name.shape)
print(name.size)
print(name.ndim)
print(name.name)
print(name.empty)

# Series methods
print(name.head())
print(name.tail())
print(name.unique())
print(name.nunique())
print(name.value_counts())
print(name.sort_values())
print(name.sort_index())

# Statistical operations
print(cgpa.sum())
print(cgpa.mean())
print(cgpa.median())
print(cgpa.mode())
print(cgpa.min())
print(cgpa.max())
print(cgpa.std())
print(cgpa.var())
print(cgpa.count())
print(cgpa.describe())

# Cumulative operations
print(cgpa.cumsum())
print(cgpa.cummax())
print(cgpa.cummin())

# Ranking
print(cgpa.rank(ascending=False))


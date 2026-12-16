import pandas as pd 
import numpy as np
import matplotlib as plt 

df = pd.read_csv("data/churn.csv")
print(df.shape)
print(df.head())
df.info()
print(df["Exited"].value_counts(normalize=True)) # this counts the number of churned and retained clients 
churn_rate = df["Exited"].mean() 
print(f'Churn Rate : {churn_rate:.2%}')
df.isna().sum()
df.duplicated().sum()
df.drop(columns=["RowNumber","Surname","CustomerId"])
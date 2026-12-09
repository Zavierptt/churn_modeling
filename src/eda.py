import pandas as pd 
import numpy as np
import matplotlib as plt 

df = pd.read_csv("data/churn.csv")
print(df.shape)
print(df.head())
df.info()
print(df["Exited"].value_counts(normalize=True))

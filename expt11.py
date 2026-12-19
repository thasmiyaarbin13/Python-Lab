import numpy as np
import pandas as pd

#titanic.csv must be present in current working directory
df=pd.read_csv("titanic.csv")
print("---first five records---")
print(df.head())
print("\n---dataset information---")
df.info()
print("\n---summary statistics---")
print(df.describe(include="all"))

shape_array=np.array(df.shape)
print("\n dataset shape[rows,columns]=",shape_array)
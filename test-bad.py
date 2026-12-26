import pandas as pd
df=pd.read_csv("test-bad.csv")
bad = df[df["units"] < 0]
print(bad)
print("The bad data:",len(bad))
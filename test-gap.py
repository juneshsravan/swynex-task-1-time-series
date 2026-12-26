import pandas as pd
df=pd.read_csv("test-gap.csv")
df["date"]=pd.to_datetime(df["date"])
df=df.sort_values(["sku","date"])
df["previous"] = df.groupby("sku")["date"].shift(1)
df["difference"] = df["date"] - df["previous"]
print(df)
print("Biggest difference:", df["difference"].max())
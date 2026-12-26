# Bring in pandas. "pd" is just a short name for it
import pandas as pd

# Open the CSV file and keep the table in a box called df
df = pd.read_csv("practice-data.csv")

# NEW: find rows that break our rule (units cannot be less than 0)
bad = df[df["units"] < 0]
print("Bad rows found:", len(bad))

# Turn the date column from text into real dates
df["date"] = pd.to_datetime(df["date"])

# Sort by product first, then by date inside each product
df = df.sort_values(["sku", "date"])

# Make a column with the date from the row above (same product only)
df["previous"] = df.groupby("sku")["date"].shift(1)

# This date minus the previous date
df["difference"] = df["date"] - df["previous"]

# Show the first 5 rows on the screen
print(df.head())

# Show the biggest difference in the whole table
print("Biggest difference:", df["difference"].max())

# Save the table as a new CSV file
df.to_csv("clean-series.csv", index=False)
print("Saved!")

# Count the rows in the table
print("Number of rows:", len(df))
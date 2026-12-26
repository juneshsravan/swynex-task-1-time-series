# Task 1: Prepare time series

By Arige. Junesh Sravan, SWYNEX ML Engineer Internship

## What I did
I sorted the sales data by SKU and date, then checked whether any days
were missing. All the data is synthetic (made up for practice).

## Result
- 160 rows in, 160 rows out
- Biggest difference between dates: 1 day, so there are no gaps
- Rows with units below 0: none

## Tools
Python 3.15 and pandas

## How to run
1. pip install pandas
2. python day1.py

## Steps
1. Open practice-data.csv
2. Check for units below 0
3. Turn the date text into real dates
4. Sort by SKU, then date
5. Get the previous date of the same SKU
6. Subtract to find the difference in days
7. Save the result as clean-series.csv

## No future values
I compare each date only with the date before it, never the date after it.

## Files
- practice-data.csv: original input, not changed
- day1.py: my code
- clean-series.csv: the clean series (main output)
- test-gap, test-empty, test-bad: small synthetic files and code for the tests
- validation-template.csv: test results
- evidence: screenshots of the tests

## Assumptions
- Each SKU should have one row for every day.
- Units can be 0 or more, but never less than 0.

## Limitations
-  The code shows where days are missing, but it does not add rows for them.
- The code counts rows with units below 0, but it does not remove them.
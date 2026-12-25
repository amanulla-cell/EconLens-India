"""
EconLens India
Indian Inflation Analysis - 2023
Source: Ministry of Statistics and Programme Implementation
General CPI, Year-on-Year Inflation (%)
https://static.pib.gov.in/WriteReadData/specificdocs/documents/2024/dec/doc20241212470901.pdf
"""

from calendar import month_name

# Monthly inflation rates from January to December
rates = [
    6.52, 6.44, 5.66, 4.70,
    4.31, 4.87, 7.44, 6.83,
    5.02, 4.87, 5.55, 5.69
]

# Calculate average inflation
average = sum(rates) / len(rates)

# Display results
print("INDIA INFLATION ANALYSIS - 2023")
print(f"Average: {average:.2f}%")

for label, rate in [
    ("Highest", max(rates)),
    ("Lowest", min(rates))
]:
    month = month_name[rates.index(rate) + 1]
    print(f"{label}: {month} ({rate:.2f}%)")

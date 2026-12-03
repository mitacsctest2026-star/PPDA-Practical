# Slip 19 - Question 3: Sales data charts (10 months)
import pandas as pd
import matplotlib.pyplot as plt

cols = ["month_number", "facecream", "facewash", "toothpaste", "bathingsoap",
        "shampoo", "moisturizer", "total_units", "total_profit"]
data = [
    [1, 2500, 1500, 5200, 9200, 1200, 1500, 21100, 211000],
    [2, 2630, 1200, 5100, 6100, 2100, 1200, 18330, 183300],
    [3, 2140, 1340, 4550, 9550, 3550, 1340, 22470, 224700],
    [4, 3400, 1130, 5870, 8870, 1870, 1130, 22270, 222700],
    [5, 3600, 1740, 4560, 7760, 1560, 1740, 20960, 209600],
    [6, 2760, 1555, 4890, 7490, 1890, 1555, 20140, 201400],
    [7, 2980, 1120, 4780, 8980, 1780, 1120, 29550, 295500],
    [8, 3700, 1400, 5860, 9960, 2860, 1400, 36140, 361400],
    [9, 3540, 1780, 6100, 8100, 2100, 1780, 23400, 234000],
    [10, 1990, 1890, 8300, 10300, 2300, 1890, 26670, 266700],
]
df = pd.DataFrame(data, columns=cols)
df.to_csv("company_sales_data.csv", index=False)
df = pd.read_csv("company_sales_data.csv")
products = cols[1:7]
months = df["month_number"]

# 1. Pie chart of total sales per product
totals = df[products].sum()
print("Total sales per product:\n", totals)
plt.figure()
plt.pie(totals, labels=products, autopct="%1.1f%%")
plt.title("Total sales by product")

# 2. Subplots: bathing soap and face wash
fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True)
ax1.plot(months, df["bathingsoap"], marker="o")
ax1.set_title("Bathing soap sales")
ax2.plot(months, df["facewash"], marker="o", color="red")
ax2.set_title("Face wash sales")
ax2.set_xlabel("Month number")
ax2.set_xticks(months)
fig.tight_layout()

# 3. Stack plot of all products
plt.figure()
plt.stackplot(months, [df[p] for p in products], labels=products)
plt.legend(loc="upper left")
plt.xlabel("Month number")
plt.ylabel("Units sold")
plt.title("All product sales")
plt.show()

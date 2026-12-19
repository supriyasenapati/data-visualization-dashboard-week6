import pandas as pd

df = pd.read_csv("sales_data.csv")

print(df.head())
print("\nColumns:")
print(df.columns.tolist())
print("\nShape:", df.shape)
print("\nData Types:")
print(df.dtypes)
print("\nSummary:")
print(df.describe())
import os
import matplotlib.pyplot as plt
import seaborn as sns

os.makedirs("visualizations", exist_ok=True)

# 1. Box Plot
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Product", y="Price")
plt.title("Price Distribution by Product")
plt.xlabel("Product")
plt.ylabel("Price")
plt.tight_layout()
plt.savefig("visualizations/box_plot.png")
plt.show()

print("Box plot ban gaya")
# 2. Violin Plot
plt.figure(figsize=(8, 5))
sns.violinplot(data=df, x="Product", y="Total_Sales")
plt.title("Total Sales Distribution by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("visualizations/violin_plot.png")
plt.show()

print("Violin plot ban gaya")
# 3. Heatmap
plt.figure(figsize=(8, 6))
corr = df[["Quantity", "Price", "Total_Sales"]].corr()
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("visualizations/heatmap.png")
plt.show()

print("Heatmap ban gaya")
# 4. Bar Chart
region_sales = df.groupby("Region")["Total_Sales"].sum()

plt.figure(figsize=(8, 5))
region_sales.plot(kind="bar", color="skyblue")
plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("visualizations/bar_chart.png")
plt.show()

print("Bar chart ban gaya")
# 5. Line Chart
df["Date"] = pd.to_datetime(df["Date"])
daily_sales = df.groupby("Date")["Total_Sales"].sum()

plt.figure(figsize=(10, 5))
daily_sales.plot(kind="line", marker="o", color="green")
plt.title("Sales Trend Over Time")
plt.xlabel("Date")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visualizations/line_chart.png")
plt.show()

print("Line chart ban gaya")
# 6. Interactive Plotly Chart
import plotly.express as px

product_sales = df.groupby("Product")["Total_Sales"].sum().reset_index()

fig = px.bar(product_sales, x="Product", y="Total_Sales",
             title="Interactive Total Sales by Product",
             color="Product")
fig.write_html("visualizations/interactive_chart.html")
fig.show()

print("Plotly chart ban gaya")
print("Saare chart taiyaar hain!")

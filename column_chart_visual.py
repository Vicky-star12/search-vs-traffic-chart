import matplotlib.pyplot as plt

# Data
dates = ["7/1/21", "7/2/21", "7/3/21", "7/4/21", "7/5/21", "7/6/21", "7/7/21"]
searches = [120, 135, 150, 160, 145, 170, 180]
traffic_sources = [100, 110, 130, 140, 120, 160, 170]

# Bar width
width = 0.4

# X-axis positions
x = range(len(dates))
x2 = [i + width for i in x]

# Plot
plt.figure(figsize=(10, 6))
plt.bar(x, searches, width=width, label="Searches", color="blue")
plt.bar(x2, traffic_sources, width=width, label="Traffic Sources", color="orange")

# Labels and title
plt.xlabel("Date")
plt.ylabel("Count")
plt.title("Searches vs. Traffic Sources")
plt.xticks([i + width / 2 for i in x], dates)
plt.legend()
plt.tight_layout()

# ✅ Save the chart as an image file
plt.savefig('column_chart_search_vs_traffic_sources.png')

# ✅ Display the chart
plt.show()

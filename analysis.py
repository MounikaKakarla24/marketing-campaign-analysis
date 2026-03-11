import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Load Data
df = pd.read_csv('data/marketing_data.csv')

# Clean up any accidental spaces in column names
df.columns = df.columns.str.strip()

print("--- Analyzing Your Campaign Data ---")

# 2. Key Analysis: Conversion Rate by Offer Type
# 'conversion' is 1 if they bought something, 0 if not.
# Taking the mean() gives us the percentage.
offer_analysis = df.groupby('offer')['conversion'].mean() * 100

print("\nConversion Rate (%) by Offer Type:")
print(offer_analysis)

# 3. Visualization: Create the Chart
plt.figure(figsize=(10, 6))
sns.barplot(x=offer_analysis.index, y=offer_analysis.values, palette='viridis')

plt.title('Which Marketing Offer Worked Best?')
plt.xlabel('Offer Type')
plt.ylabel('Conversion Rate (%)')

# 4. Save the result
plt.savefig('campaign_performance.png')
print("\n--- Success! Chart saved as 'campaign_performance.png' ---")

# 5. Bonus: Channel Performance
channel_analysis = df.groupby('channel')['conversion'].mean() * 100
print("\nConversion Rate (%) by Channel (Web vs Phone):")
print(channel_analysis)
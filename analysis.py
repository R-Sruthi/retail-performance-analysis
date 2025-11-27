# Retail Performance Analysis - 2024 Quarterly Data
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Data
quarters = ['Q1', 'Q2', 'Q3', 'Q4']
turnover_ratios = [3.71, 2.25, 6.86, 9.51]
target = 8.0

# Create DataFrame
df = pd.DataFrame({'Quarter': quarters, 'Turnover Ratio': turnover_ratios})

# Calculate Average
average_turnover = df['Turnover Ratio'].mean()
print(f"Average Inventory Turnover Ratio: {average_turnover:.2f}")

# Visualization
plt.figure(figsize=(10, 6))
sns.set_style("whitegrid")

# Plot Trend
sns.lineplot(data=df, x='Quarter', y='Turnover Ratio', marker='o', label='Actual Turnover', linewidth=2.5)

# Plot Target
plt.axhline(y=target, color='r', linestyle='--', label=f'Industry Target ({target})')

# Annotate values
for i, ratio in enumerate(turnover_ratios):
    plt.text(i, ratio + 0.2, f'{ratio}', ha='center', va='bottom')

plt.title('Inventory Turnover Ratio vs Industry Target (2024)', fontsize=14)
plt.xlabel('Quarter', fontsize=12)
plt.ylabel('Turnover Ratio', fontsize=12)
plt.legend()
plt.ylim(0, 12)
plt.tight_layout()

# Save plot
plt.savefig('turnover_trend.png')
print("Visualization saved as turnover_trend.png")

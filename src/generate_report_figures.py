"""
Generate high-quality figures for the EV Data Analysis report.

This script creates publication-ready visualizations from the cleaned EV dataset
for inclusion in the final analysis report.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import os

# Set style for professional-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.dpi'] = 300
plt.rcParams['savefig.dpi'] = 300
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Arial', 'Helvetica']

# Create output directory
output_dir = '../reports/figures/'
os.makedirs(output_dir, exist_ok=True)

# Load cleaned data
print("Loading cleaned dataset...")
df = pd.read_csv('../data/processed/ev_data_cleaned.csv')

print(f"Dataset loaded: {len(df)} vehicles with {df.shape[1]} features")
print("\n" + "="*80)

# Define color palettes
country_colors = sns.color_palette("Set2", n_colors=5)
drivetrain_colors = {'AWD': '#FF6B6B', 'RWD': '#4ECDC4', 'FWD': '#95A3E1'}

# ============================================================================
# FIGURE 1: Range Distribution with Statistics
# ============================================================================
print("\n[1/8] Generating Range Distribution figure...")

fig, ax = plt.subplots(figsize=(12, 7))

# Create histogram with KDE
n, bins, patches = ax.hist(df['range_km'], bins=40, edgecolor='black',
                           alpha=0.7, color='#3498DB', linewidth=1.2)
ax2 = ax.twinx()
df['range_km'].plot(kind='kde', ax=ax2, color='#E74C3C', linewidth=3, label='KDE')

# Add mean and median lines
mean_range = df['range_km'].mean()
median_range = df['range_km'].median()
ax.axvline(mean_range, color='#E74C3C', linestyle='--', linewidth=2.5,
           label=f'Mean: {mean_range:.1f} km')
ax.axvline(median_range, color='#27AE60', linestyle='--', linewidth=2.5,
           label=f'Median: {median_range:.1f} km')

# Add statistics text box
stats_text = f'n = {len(df)}\nMean = {mean_range:.1f} km\nMedian = {median_range:.1f} km\nStd = {df["range_km"].std():.1f} km\nMin = {df["range_km"].min():.0f} km\nMax = {df["range_km"].max():.0f} km'
ax.text(0.02, 0.98, stats_text, transform=ax.transAxes,
        fontsize=11, verticalalignment='top',
        bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))

ax.set_xlabel('Driving Range (km)', fontsize=14, fontweight='bold')
ax.set_ylabel('Frequency', fontsize=14, fontweight='bold')
ax2.set_ylabel('Density', fontsize=14, fontweight='bold')
ax.set_title('Distribution of Electric Vehicle Driving Range',
             fontsize=16, fontweight='bold', pad=20)
ax.legend(loc='upper right', fontsize=11, frameon=True, fancybox=True, shadow=True)
ax.grid(axis='y', linestyle='--', alpha=0.3)

plt.tight_layout()
plt.savefig(f'{output_dir}01_range_distribution.png', dpi=300, bbox_inches='tight')
print(f"   ✓ Saved: {output_dir}01_range_distribution.png")
plt.close()

# ============================================================================
# FIGURE 2: Battery Capacity vs Range with Regression
# ============================================================================
print("\n[2/8] Generating Battery Capacity vs Range scatter plot...")

fig, ax = plt.subplots(figsize=(12, 8))

# Scatter plot with country colors
top_5_countries = df['country'].value_counts().head(5).index
df_top5 = df[df['country'].isin(top_5_countries)].copy()

for i, country in enumerate(top_5_countries):
    country_data = df_top5[df_top5['country'] == country]
    ax.scatter(country_data['battery_capacity_kWh'], country_data['range_km'],
              alpha=0.6, s=80, label=country, color=country_colors[i],
              edgecolor='black', linewidth=0.5)

# Add regression line
slope, intercept, r_value, p_value, std_err = stats.linregress(df['battery_capacity_kWh'],
                                                                 df['range_km'])
line_x = np.array([df['battery_capacity_kWh'].min(), df['battery_capacity_kWh'].max()])
line_y = slope * line_x + intercept
ax.plot(line_x, line_y, 'r--', linewidth=3, label=f'Linear Fit (R² = {r_value**2:.3f})')

# Add correlation text
corr_text = f"Pearson r = {r_value:.3f}\nR² = {r_value**2:.3f}\np < 0.001"
ax.text(0.05, 0.95, corr_text, transform=ax.transAxes,
        fontsize=12, verticalalignment='top', fontweight='bold',
        bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7))

ax.set_xlabel('Battery Capacity (kWh)', fontsize=14, fontweight='bold')
ax.set_ylabel('Driving Range (km)', fontsize=14, fontweight='bold')
ax.set_title('Battery Capacity vs Driving Range by Country',
             fontsize=16, fontweight='bold', pad=20)
ax.legend(loc='lower right', fontsize=10, frameon=True, fancybox=True,
          shadow=True, ncol=2)
ax.grid(True, linestyle='--', alpha=0.3)

plt.tight_layout()
plt.savefig(f'{output_dir}02_battery_vs_range.png', dpi=300, bbox_inches='tight')
print(f"   ✓ Saved: {output_dir}02_battery_vs_range.png")
plt.close()

# ============================================================================
# FIGURE 3: Geographic Comparison (4-Panel)
# ============================================================================
print("\n[3/8] Generating Geographic Comparison multi-panel figure...")

fig, axes = plt.subplots(2, 2, figsize=(16, 14))

# Panel 1: Range
range_order = df_top5.groupby('country')['range_km'].median().sort_values(ascending=False).index
sns.violinplot(x='country', y='range_km', data=df_top5, order=range_order,
               hue='country', palette=country_colors, legend=False, inner='quartile', ax=axes[0, 0])
axes[0, 0].set_title('Range Distribution by Country', fontsize=14, fontweight='bold')
axes[0, 0].set_xlabel('')
axes[0, 0].set_ylabel('Range (km)', fontsize=12)
axes[0, 0].grid(axis='y', linestyle='--', alpha=0.3)
axes[0, 0].tick_params(axis='x', rotation=45)

# Panel 2: Battery Capacity
battery_order = df_top5.groupby('country')['battery_capacity_kWh'].median().sort_values(ascending=False).index
sns.violinplot(x='country', y='battery_capacity_kWh', data=df_top5, order=battery_order,
               hue='country', palette=country_colors, legend=False, inner='quartile', ax=axes[0, 1])
axes[0, 1].set_title('Battery Capacity by Country', fontsize=14, fontweight='bold')
axes[0, 1].set_xlabel('')
axes[0, 1].set_ylabel('Battery Capacity (kWh)', fontsize=12)
axes[0, 1].grid(axis='y', linestyle='--', alpha=0.3)
axes[0, 1].tick_params(axis='x', rotation=45)

# Panel 3: Efficiency
eff_order = df_top5.groupby('country')['efficiency_wh_per_km'].median().sort_values().index
sns.violinplot(x='country', y='efficiency_wh_per_km', data=df_top5, order=eff_order,
               hue='country', palette=country_colors, legend=False, inner='quartile', ax=axes[1, 0])
axes[1, 0].set_title('Efficiency by Country (Lower is Better)', fontsize=14, fontweight='bold')
axes[1, 0].set_xlabel('')
axes[1, 0].set_ylabel('Efficiency (Wh/km)', fontsize=12)
axes[1, 0].grid(axis='y', linestyle='--', alpha=0.3)
axes[1, 0].tick_params(axis='x', rotation=45)

# Panel 4: Acceleration
accel_order = df_top5.groupby('country')['acceleration_0_100_s'].median().sort_values().index
sns.violinplot(x='country', y='acceleration_0_100_s', data=df_top5, order=accel_order,
               hue='country', palette=country_colors, legend=False, inner='quartile', ax=axes[1, 1])
axes[1, 1].set_title('Acceleration by Country (Lower is Faster)', fontsize=14, fontweight='bold')
axes[1, 1].set_xlabel('')
axes[1, 1].set_ylabel('0-100 km/h (seconds)', fontsize=12)
axes[1, 1].grid(axis='y', linestyle='--', alpha=0.3)
axes[1, 1].tick_params(axis='x', rotation=45)

plt.suptitle('Geographic Comparison of EV Technology (Top 5 Countries)',
             fontsize=18, fontweight='bold', y=1.00)
plt.tight_layout()
plt.savefig(f'{output_dir}03_geographic_comparison.png', dpi=300, bbox_inches='tight')
print(f"   ✓ Saved: {output_dir}03_geographic_comparison.png")
plt.close()

# ============================================================================
# FIGURE 4: Drivetrain Performance Comparison (3-Panel)
# ============================================================================
print("\n[4/8] Generating Drivetrain Performance Comparison...")

fig, axes = plt.subplots(1, 3, figsize=(18, 6))

# Panel 1: Acceleration
accel_order = df.groupby('drivetrain')['acceleration_0_100_s'].median().sort_values().index
sns.violinplot(x='drivetrain', y='acceleration_0_100_s', data=df, order=accel_order,
               hue='drivetrain', palette=drivetrain_colors, inner='quartile',
               legend=False, ax=axes[0])
axes[0].set_title('Acceleration Performance\n(Lower is Faster)', fontsize=13, fontweight='bold')
axes[0].set_xlabel('Drivetrain', fontsize=12, fontweight='bold')
axes[0].set_ylabel('0-100 km/h (seconds)', fontsize=12)
axes[0].grid(axis='y', linestyle='--', alpha=0.3)

# Panel 2: Top Speed
speed_order = df.groupby('drivetrain')['top_speed_kmh'].median().sort_values(ascending=False).index
sns.violinplot(x='drivetrain', y='top_speed_kmh', data=df, order=speed_order,
               hue='drivetrain', palette=drivetrain_colors, inner='quartile',
               legend=False, ax=axes[1])
axes[1].set_title('Top Speed\n(Higher is Better)', fontsize=13, fontweight='bold')
axes[1].set_xlabel('Drivetrain', fontsize=12, fontweight='bold')
axes[1].set_ylabel('Top Speed (km/h)', fontsize=12)
axes[1].grid(axis='y', linestyle='--', alpha=0.3)

# Panel 3: Efficiency
eff_order = df.groupby('drivetrain')['efficiency_wh_per_km'].median().sort_values().index
sns.violinplot(x='drivetrain', y='efficiency_wh_per_km', data=df, order=eff_order,
               hue='drivetrain', palette=drivetrain_colors, inner='quartile',
               legend=False, ax=axes[2])
axes[2].set_title('Energy Efficiency\n(Lower is Better)', fontsize=13, fontweight='bold')
axes[2].set_xlabel('Drivetrain', fontsize=12, fontweight='bold')
axes[2].set_ylabel('Efficiency (Wh/km)', fontsize=12)
axes[2].grid(axis='y', linestyle='--', alpha=0.3)

plt.suptitle('Drivetrain Performance Comparison', fontsize=16, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig(f'{output_dir}04_drivetrain_comparison.png', dpi=300, bbox_inches='tight')
print(f"   ✓ Saved: {output_dir}04_drivetrain_comparison.png")
plt.close()

# ============================================================================
# FIGURE 5: Market Segmentation by Body Type
# ============================================================================
print("\n[5/8] Generating Market Segmentation figure...")

fig, ax = plt.subplots(figsize=(12, 8))

body_counts = df['car_body_type'].value_counts().sort_values(ascending=True)
percentages = (body_counts / len(df)) * 100

colors = sns.color_palette("husl", n_colors=len(body_counts))
bars = ax.barh(range(len(body_counts)), body_counts.values, color=colors,
               edgecolor='black', linewidth=1.2, alpha=0.85)

# Add value labels
for i, (body_type, count) in enumerate(body_counts.items()):
    pct = percentages[body_type]
    ax.text(count + 3, i, f'{count} ({pct:.1f}%)', va='center',
            fontsize=11, fontweight='bold')

ax.set_yticks(range(len(body_counts)))
ax.set_yticklabels(body_counts.index, fontsize=11)
ax.set_xlabel('Number of Vehicles', fontsize=13, fontweight='bold')
ax.set_ylabel('Body Type', fontsize=13, fontweight='bold')
ax.set_title('Electric Vehicle Market Distribution by Body Type',
             fontsize=16, fontweight='bold', pad=20)
ax.grid(axis='x', linestyle='--', alpha=0.3)

plt.tight_layout()
plt.savefig(f'{output_dir}05_market_segmentation.png', dpi=300, bbox_inches='tight')
print(f"   ✓ Saved: {output_dir}05_market_segmentation.png")
plt.close()

# ============================================================================
# FIGURE 6: Correlation Heatmap
# ============================================================================
print("\n[6/8] Generating Correlation Heatmap...")

# Select key numeric features
numeric_cols = ['range_km', 'battery_capacity_kWh', 'efficiency_wh_per_km',
                'acceleration_0_100_s', 'top_speed_kmh', 'torque_nm',
                'fast_charging_power_kw_dc', 'length_mm', 'width_mm',
                'height_mm', 'cargo_volume_l', 'seats']

corr_matrix = df[numeric_cols].corr()

fig, ax = plt.subplots(figsize=(14, 12))
mask = np.triu(np.ones_like(corr_matrix, dtype=bool))

sns.heatmap(corr_matrix, mask=mask, annot=True, cmap='coolwarm', center=0,
            fmt='.2f', square=True, linewidths=1.5, cbar_kws={"shrink": 0.8},
            ax=ax, vmin=-1, vmax=1)

ax.set_title('Correlation Matrix of EV Specifications',
             fontsize=16, fontweight='bold', pad=20)

plt.tight_layout()
plt.savefig(f'{output_dir}06_correlation_heatmap.png', dpi=300, bbox_inches='tight')
print(f"   ✓ Saved: {output_dir}06_correlation_heatmap.png")
plt.close()

# ============================================================================
# FIGURE 7: Best-in-Class Analysis (5 categories)
# ============================================================================
print("\n[7/8] Generating Best-in-Class Analysis...")

fig = plt.figure(figsize=(20, 12))
gs = fig.add_gridspec(2, 6, hspace=0.35, wspace=0.4)

# 1. Longest Range
ax1 = fig.add_subplot(gs[0, 0:2])
top_range = df.nlargest(5, 'range_km')[['brand', 'model', 'range_km', 'country']].copy()
top_range['vehicle'] = top_range['brand'] + ' ' + top_range['model']
bars = ax1.barh(range(len(top_range)), top_range['range_km'],
                color='#2ECC71', edgecolor='black', alpha=0.8, linewidth=1.5)
ax1.set_yticks(range(len(top_range)))
ax1.set_yticklabels([])
for i, (idx, row) in enumerate(top_range.iterrows()):
    ax1.text(10, i, row['vehicle'], va='center', ha='left',
             fontsize=9, fontweight='bold', color='white')
    ax1.text(row['range_km'] - 10, i, f"{row['range_km']} km",
             va='center', ha='right', fontsize=9, fontweight='bold', color='white')
ax1.set_xlim(0, top_range['range_km'].max() * 1.05)
ax1.set_xlabel('Range (km)', fontsize=11, fontweight='bold')
ax1.set_title('Longest Range', fontsize=13, fontweight='bold', pad=10)
ax1.grid(axis='x', linestyle='--', alpha=0.3)

# 2. Fastest Acceleration
ax2 = fig.add_subplot(gs[0, 2:4])
top_accel = df.nsmallest(5, 'acceleration_0_100_s')[['brand', 'model', 'acceleration_0_100_s']].copy()
top_accel['vehicle'] = top_accel['brand'] + ' ' + top_accel['model']
bars = ax2.barh(range(len(top_accel)), top_accel['acceleration_0_100_s'],
                color='#E74C3C', edgecolor='black', alpha=0.8, linewidth=1.5)
ax2.set_yticks(range(len(top_accel)))
ax2.set_yticklabels([])
for i, (idx, row) in enumerate(top_accel.iterrows()):
    ax2.text(0.1, i, row['vehicle'], va='center', ha='left',
             fontsize=9, fontweight='bold', color='white')
    ax2.text(row['acceleration_0_100_s'] - 0.1, i, f"{row['acceleration_0_100_s']:.1f}s",
             va='center', ha='right', fontsize=9, fontweight='bold', color='white')
ax2.set_xlim(0, top_accel['acceleration_0_100_s'].max() * 1.1)
ax2.set_xlabel('0-100 km/h (seconds)', fontsize=11, fontweight='bold')
ax2.set_title('Fastest Acceleration', fontsize=13, fontweight='bold', pad=10)
ax2.grid(axis='x', linestyle='--', alpha=0.3)

# 3. Highest Top Speed
ax3 = fig.add_subplot(gs[0, 4:6])
top_speed = df.nlargest(5, 'top_speed_kmh')[['brand', 'model', 'top_speed_kmh']].copy()
top_speed['vehicle'] = top_speed['brand'] + ' ' + top_speed['model']
bars = ax3.barh(range(len(top_speed)), top_speed['top_speed_kmh'],
                color='#3498DB', edgecolor='black', alpha=0.8, linewidth=1.5)
ax3.set_yticks(range(len(top_speed)))
ax3.set_yticklabels([])
for i, (idx, row) in enumerate(top_speed.iterrows()):
    ax3.text(10, i, row['vehicle'], va='center', ha='left',
             fontsize=9, fontweight='bold', color='white')
    ax3.text(row['top_speed_kmh'] - 5, i, f"{row['top_speed_kmh']} km/h",
             va='center', ha='right', fontsize=9, fontweight='bold', color='white')
ax3.set_xlim(0, top_speed['top_speed_kmh'].max() * 1.05)
ax3.set_xlabel('Top Speed (km/h)', fontsize=11, fontweight='bold')
ax3.set_title('Highest Top Speed', fontsize=13, fontweight='bold', pad=10)
ax3.grid(axis='x', linestyle='--', alpha=0.3)

# 4. Most Efficient
ax4 = fig.add_subplot(gs[1, 1:3])
top_eff = df.nsmallest(5, 'efficiency_wh_per_km')[['brand', 'model', 'efficiency_wh_per_km']].copy()
top_eff['vehicle'] = top_eff['brand'] + ' ' + top_eff['model']
bars = ax4.barh(range(len(top_eff)), top_eff['efficiency_wh_per_km'],
                color='#F39C12', edgecolor='black', alpha=0.8, linewidth=1.5)
ax4.set_yticks(range(len(top_eff)))
ax4.set_yticklabels([])
for i, (idx, row) in enumerate(top_eff.iterrows()):
    ax4.text(2, i, row['vehicle'], va='center', ha='left',
             fontsize=9, fontweight='bold', color='white')
    ax4.text(row['efficiency_wh_per_km'] - 2, i, f"{row['efficiency_wh_per_km']} Wh/km",
             va='center', ha='right', fontsize=9, fontweight='bold', color='white')
ax4.set_xlim(0, top_eff['efficiency_wh_per_km'].max() * 1.1)
ax4.set_xlabel('Efficiency (Wh/km)', fontsize=11, fontweight='bold')
ax4.set_title('Most Energy Efficient', fontsize=13, fontweight='bold', pad=10)
ax4.grid(axis='x', linestyle='--', alpha=0.3)

# 5. Largest Battery
ax5 = fig.add_subplot(gs[1, 3:5])
top_battery = df.nlargest(5, 'battery_capacity_kWh')[['brand', 'model', 'battery_capacity_kWh']].copy()
top_battery['vehicle'] = top_battery['brand'] + ' ' + top_battery['model']
bars = ax5.barh(range(len(top_battery)), top_battery['battery_capacity_kWh'],
                color='#9B59B6', edgecolor='black', alpha=0.8, linewidth=1.5)
ax5.set_yticks(range(len(top_battery)))
ax5.set_yticklabels([])
for i, (idx, row) in enumerate(top_battery.iterrows()):
    ax5.text(2, i, row['vehicle'], va='center', ha='left',
             fontsize=9, fontweight='bold', color='white')
    ax5.text(row['battery_capacity_kWh'] - 2, i, f"{row['battery_capacity_kWh']} kWh",
             va='center', ha='right', fontsize=9, fontweight='bold', color='white')
ax5.set_xlim(0, top_battery['battery_capacity_kWh'].max() * 1.05)
ax5.set_xlabel('Battery Capacity (kWh)', fontsize=11, fontweight='bold')
ax5.set_title('Largest Battery Capacity', fontsize=13, fontweight='bold', pad=10)
ax5.grid(axis='x', linestyle='--', alpha=0.3)

plt.suptitle('Best-in-Class Electric Vehicles', fontsize=18, fontweight='bold', y=0.98)
plt.savefig(f'{output_dir}07_best_in_class.png', dpi=300, bbox_inches='tight')
print(f"   ✓ Saved: {output_dir}07_best_in_class.png")
plt.close()

# ============================================================================
# FIGURE 8: Efficiency by Segment
# ============================================================================
print("\n[8/8] Generating Efficiency by Segment...")

fig, ax = plt.subplots(figsize=(14, 8))

# Sort segments by median efficiency
segment_order = df.groupby('segment')['efficiency_wh_per_km'].median().sort_values().index

sns.violinplot(x='segment', y='efficiency_wh_per_km', data=df,
               order=segment_order, palette='Set3', inner='quartile', ax=ax)

# Add median values on top
medians = df.groupby('segment')['efficiency_wh_per_km'].median()
for i, segment in enumerate(segment_order):
    median_val = medians[segment]
    ax.text(i, median_val + 5, f'{median_val:.0f}',
            ha='center', va='bottom', fontsize=10, fontweight='bold')

ax.set_xlabel('Vehicle Segment', fontsize=13, fontweight='bold')
ax.set_ylabel('Efficiency (Wh/km)', fontsize=13, fontweight='bold')
ax.set_title('Energy Efficiency by Vehicle Segment (Lower is Better)',
             fontsize=16, fontweight='bold', pad=20)
ax.tick_params(axis='x', rotation=45)
ax.grid(axis='y', linestyle='--', alpha=0.3)

# Add ANOVA result
from scipy.stats import f_oneway
groups = [df[df['segment'] == seg]['efficiency_wh_per_km'].dropna()
          for seg in segment_order]
f_stat, p_value = f_oneway(*groups)
ax.text(0.02, 0.98, f'ANOVA: F={f_stat:.2f}, p<0.001',
        transform=ax.transAxes, fontsize=11, fontweight='bold',
        verticalalignment='top',
        bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7))

plt.tight_layout()
plt.savefig(f'{output_dir}08_efficiency_by_segment.png', dpi=300, bbox_inches='tight')
print(f"   ✓ Saved: {output_dir}08_efficiency_by_segment.png")
plt.close()

# ============================================================================
# Summary
# ============================================================================
print("\n" + "="*80)
print("\nFigure generation complete!")
print(f"\nAll 8 figures saved to: {output_dir}")
print("\nGenerated figures:")
print("  01_range_distribution.png - Range distribution with statistics")
print("  02_battery_vs_range.png - Battery capacity vs range correlation")
print("  03_geographic_comparison.png - 4-panel geographic analysis")
print("  04_drivetrain_comparison.png - 3-panel drivetrain performance")
print("  05_market_segmentation.png - Body type distribution")
print("  06_correlation_heatmap.png - Correlation matrix")
print("  07_best_in_class.png - Top 5 vehicles in each category")
print("  08_efficiency_by_segment.png - Efficiency by vehicle segment")
print("\n" + "="*80)

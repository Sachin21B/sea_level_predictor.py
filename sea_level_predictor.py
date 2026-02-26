import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # 1. Import data from epa-sea-level.csv
    df = pd.read_csv('epa-sea-level.csv')

    # 2. Create scatter plot
    plt.figure(figsize=(10, 6))
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], label='Original Data', color='blue', s=10)

    # 3. Create first line of best fit (using all data)
    # 1880 se 2050 tak ki prediction ke liye
    reg_all = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    x_pred1 = pd.Series([i for i in range(1880, 2051)])
    y_pred1 = reg_all.slope * x_pred1 + reg_all.intercept
    plt.plot(x_pred1, y_pred1, 'r', label='Best Fit Line 1 (1880-2050)')

    # 4. Create second line of best fit (using data from year 2000 onwards)
    # Taaki recent trend ke base par 2050 predict kar sakein
    df_recent = df[df['Year'] >= 2000]
    reg_recent = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    x_pred2 = pd.Series([i for i in range(2000, 2051)])
    y_pred2 = reg_recent.slope * x_pred2 + reg_recent.intercept
    plt.plot(x_pred2, y_pred2, 'green', label='Best Fit Line 2 (2000-2050)')

    # 5. Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()
    
    # 6. Save plot and return data for testing
    plt.savefig('sea_level_plot.png')
    return plt.gca()
  

import kagglehub
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

import os

# downloading the data set to create the path
path = kagglehub.dataset_download("ziya07/smart-meter-electricity-consumption-dataset")

files = os.listdir(path)

# reading csv file through pandas
df = pd.read_csv(f"{path}/{files[0]}")

# prints the first row and all the categories
print(df.head())
print(df.columns.tolist())

# sets time stamp to x axis and electricity consumed
df['Timestamp'] = pd.to_datetime(df['Timestamp'])
df = df.sort_values('Timestamp')

fig, axes = plt.subplots(4, 1, figsize=(14, 16))

# defining a seperation of data by months
months = ['January', 'February', 'March', 'April']

# creates a graph of Electricity consumption vs Time for each month b/w Jan and April
for i, (ax, month_name) in enumerate(zip(axes, months), start=1):
    month_df = df[df['Timestamp'].dt.month == i]
    ax.plot(month_df['Timestamp'], month_df['Electricity_Consumed'], color='steelblue', linewidth=0.8)
    ax.set_title(f'Electricity Consumption - {month_name} 2024')
    ax.set_xlabel('Time')
    ax.set_ylabel('Electricity Consumed')


plt.tight_layout()

# gives a padding at the bottom of the x axis for each graph
for ax in axes:
    ax.tick_params(axis='x', pad=10)

plt.subplots_adjust(hspace=0.5, bottom=0.08)

plt.show()

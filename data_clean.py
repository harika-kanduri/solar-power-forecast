import pandas as pd
import matplotlib.pyplot as plt

gen_df = pd.read_csv("Plant_1_Generation_Data.csv")
weather_df = pd.read_csv("Plant_1_Weather_Sensor_Data.csv")

# Convert to datetime
gen_df['DATE_TIME'] = pd.to_datetime(gen_df['DATE_TIME'])
weather_df['DATE_TIME'] = pd.to_datetime(weather_df['DATE_TIME'])

# Merge datasets
df = pd.merge(gen_df, weather_df, on='DATE_TIME')

# Drop duplicate columns
df = df.drop(['PLANT_ID_y', 'SOURCE_KEY_y'], axis=1)

# Rename columns for clarity
df = df.rename(columns={'PLANT_ID_x': 'PLANT_ID',
                        'SOURCE_KEY_x': 'SOURCE_KEY'})

df = df[['DATE_TIME',
         'AC_POWER',
         'IRRADIATION',
         'AMBIENT_TEMPERATURE',
         'MODULE_TEMPERATURE'
         ]]

# Set datetime as index
df.set_index('DATE_TIME', inplace=True)

# Convert to daily data
df_daily = df.resample('D').mean()

# Convert index back to column
df_daily.reset_index(inplace=True)
df_daily.rename(columns={
    'DATE_TIME': 'ds',
    'AC_POWER': 'y'
}, inplace=True)

# Save cleaned dats
df_daily.to_csv("cleaned_data.csv", index=False)

print("Data cleaned and saved as cleaned_data.csv")
print(df_daily.head())
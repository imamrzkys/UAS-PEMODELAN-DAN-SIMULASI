import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)

# Generate 365 days of data
start_date = datetime(2023, 1, 1)
dates = [start_date + timedelta(days=i) for i in range(365)]

# Create data for two regions
regions = ['Jakarta', 'Surabaya']
data = []

for region in regions:
    base_aqi = 120 if region == 'Jakarta' else 90
    
    for i, date in enumerate(dates):
        # Seasonal patterns
        seasonal_factor = 20 * np.sin(2 * np.pi * i / 365)
        
        # Weekly patterns (higher on weekdays)
        weekly_factor = 15 if date.weekday() < 5 else -10
        
        # Random noise
        noise = np.random.normal(0, 10)
        
        # Generate features
        vehicle_count = np.random.randint(5000, 15000) + weekly_factor * 100
        industrial_activity = np.random.uniform(0.5, 1.0)
        construction_activity = np.random.uniform(0.3, 0.9)
        public_transport_usage = np.random.uniform(0.4, 0.8)
        wind_speed = np.random.uniform(1, 15)
        precipitation = np.random.uniform(0, 50) if np.random.random() > 0.7 else 0
        
        # Calculate AQI with some relationship to features
        aqi = (base_aqi + seasonal_factor + weekly_factor + noise +
               0.003 * vehicle_count +
               20 * industrial_activity +
               15 * construction_activity -
               10 * public_transport_usage -
               0.5 * wind_speed -
               0.3 * precipitation)
        
        aqi = max(0, aqi)  # Ensure non-negative
        
        # PM2.5 is roughly correlated with AQI
        pm25 = aqi * 0.4 + np.random.normal(0, 5)
        pm25 = max(0, pm25)
        
        data.append({
            'date': date.strftime('%Y-%m-%d'),
            'region': region,
            'AQI': round(aqi, 2),
            'PM2.5': round(pm25, 2),
            'vehicle_count': vehicle_count,
            'industrial_activity': round(industrial_activity, 3),
            'construction_activity': round(construction_activity, 3),
            'public_transport_usage': round(public_transport_usage, 3),
            'wind_speed': round(wind_speed, 2),
            'precipitation': round(precipitation, 2)
        })

df = pd.DataFrame(data)
df.to_csv('sample_aqi_data.csv', index=False)

print(f"Sample dataset created: {len(df)} records")
print(f"Regions: {df['region'].unique()}")
print(f"Date range: {df['date'].min()} to {df['date'].max()}")
print(f"\nFirst few rows:")
print(df.head())
print(f"\nStatistics:")
print(df.describe())

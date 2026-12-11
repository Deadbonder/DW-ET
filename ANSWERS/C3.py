import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sensor = pd.DataFrame({
    'device': ['D1','D2','D1','D3','D2','D1','D3','D2','D3','D1','D2','D3','D1'],
    'ts': ['2026-11-01 08:00', '2026-11-01 08:00', '2026-11-01 9:00', '2026-11-01 9:00', '2026-11-01 9:00', '2026-11-01 10:00',  '2026-11-01 10:00',  '2026-11-01 10:00',  '2026-11-01 11:00', '2026-11-01 11:00', '2026-11-01 11:00', '2026-11-01 08:00', '2026-11-01 08:00' ],
    'temp': [22.5, 24.0, np.nan, 30.5, 24.5, 23.5, 31.0, 999.0, 32.0, 24.0, np.nan, 29.5, 22.5],
    'humidity': [45, 50, 47, 60, np.nan, 46, 62, 52, 65, 48, 53, 58, 45],
    'zone': ['North', 'South', 'North', 'EAST','south','north','east','SOUTH','East','North','south','east','North']
})

clean = (
    sensor
    .drop_duplicates()
    .assign(
        zone=lambda d: d['zone'].str.strip().str.title(),
        ts=lambda d: pd.to_datetime(d['ts']),
        hour=lambda d: d['ts'].dt.hour,
        temp=lambda d: d['temp'].mask(d['temp'] > 100),
    )
    .assign(
        temp=lambda d: d['temp'].fillna(d.groupby('device')['temp'].transform('mean')),
        humidity=lambda d: d['humidity'].fillna(d.groupby('zone')['humidity'].transform('median')),
    )
)
print(clean)
print(clean.loc[4, 'humidity'])

pivot = clean.pivot_table(index='hour', columns='device', values='temp', aggfunc='mean').round(2)
print(pivot)

summary = clean.groupby('device').agg(
    readings=('temp', 'size'),
    avg_temp=('temp', 'mean'),
    max_temp=('temp', 'max'),
    avg_humidity=('humidity', 'mean'),
).round(2)
print(summary)

clean['hot'] = clean['temp'] > clean.groupby('zone')['temp'].transform('mean')
print(clean['hot'].sum())

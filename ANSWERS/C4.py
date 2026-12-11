import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

drivers_df = pd.DataFrame({
    'driver_id': [1, 2, 3, 4, 5, 6, 7],
    'name': ['Arjun', 'Bela', 'Chirag', 'Dimple', 'Eshan', 'Farah', 'Gopal'],
    'city': ['Jaipur', 'Delhi', 'Jaipur', 'Mumbai', 'Delhi', 'Mumbai', 'Pune'],
    'referred_by': pd.array([None, 1, 1, 2, 2, None, 3], dtype='Int64'),  # driver_id of the driver who referred them
    'rating': [4.8, 4.5, 4.2, 4.9, 3.9, 4.6, 4.0],
})

rides_df = pd.DataFrame({
    'ride_id': [301, 302, 303, 304, 305, 306, 307, 308, 309, 310, 311, 312],
    'driver_id': [1, 2, 1, 3, 4, 2, 5, 1, 4, 3, 7, 5],
    'rider': ['R1', 'R2', 'R3', 'R1', 'R4', 'R5', 'R2', 'R4', 'R3', 'R5', 'R1', 'R4'],
    'fare': [250, 400, 180, 320, 600, 150, 280, 350, 500, 220, 300, 450],
    'distance_km': [10.0, 18.5, 6.0, 14.0, 25.0, 5.0, 12.0, 15.0, 20.0, 9.0, 11.0, 19.0],
    'ride_date': pd.to_datetime(['2026-11-01', '2026-11-01', '2026-11-02', '2026-11-03', '2026-11-03', '2026-11-04',
                                 '2026-11-05', '2026-11-06', '2026-11-07', '2026-11-08', '2026-11-09', '2026-11-10']),
    'status': ['Completed', 'Completed', 'Cancelled', 'Completed', 'Completed', np.nan,
               'Completed', 'Completed', 'Cancelled', 'Completed', 'Completed', 'Completed'],
})

rides = rides_df.merge(drivers_df[['driver_id', 'name', 'city']], on='driver_id', how='left')
rides['status'] = rides['status'].fillna('Unknown')
rides['ride_date'] = pd.to_datetime(rides['ride_date'])
completed = rides[rides['status'] == 'Completed']

city_fare = completed.groupby('city')['fare'].sum().sort_values(ascending=False)
day_fare = completed.groupby('ride_date')['fare'].sum()

fig, ax = plt.subplots(2, 2, figsize=(12, 9))

sns.barplot(x=city_fare.index, y=city_fare.values, ax=ax[0, 0])
ax[0, 0].set_title('Total Completed fare by city')
ax[0, 0].set_ylabel('fare')

sns.histplot(data=rides, x='fare', bins=6, ax=ax[0, 1])
ax[0, 1].set_title('Fare distribution (all rides)')

sns.scatterplot(data=rides, x='distance_km', y='fare', hue='status', s=80, ax=ax[1, 0])
ax[1, 0].set_title('Distance vs fare by status')

sns.lineplot(x=day_fare.index, y=day_fare.values, marker='o', ax=ax[1, 1])
ax[1, 1].set_title('Total Completed fare per day')
ax[1, 1].set_ylabel('fare')
ax[1, 1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.show()

print(city_fare)
print(day_fare.idxmax().date(), day_fare.max())
print(round(rides['distance_km'].corr(rides['fare']), 2))

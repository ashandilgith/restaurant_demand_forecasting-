import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_restaurant_data(days=365):
    """
    Generates synthetic daily customer counts with weekly seasonality.
    """
    # 1. Create a date range
    date_range = pd.date_range(end=datetime.today(), periods=days)
    
    data = []
    base_customers = 50  # Minimum daily customers
    
    for date in date_range:
        # 2. Add Weekly Seasonality
        # Monday=0, Sunday=6. Restaurants are busier on weekends (Fri/Sat/Sun)
        day_of_week = date.weekday()
        seasonality = 0
        
        if day_of_week >= 4: # Friday (4), Saturday (5), Sunday (6)
            seasonality = 40 # Add 40 extra customers
        elif day_of_week == 0: # Monday blues
            seasonality = -10
            
        # 3. Add Random Noise (0 to 20 random customers)
        noise = np.random.randint(0, 20)
        
        total = base_customers + seasonality + noise
        data.append([date, total])
        
    # 4. Create DataFrame
    df = pd.DataFrame(data, columns=['date', 'customers'])
    return df

if __name__ == "__main__":
    df = generate_restaurant_data()
    df.to_csv('restaurant_data.csv', index=False)
    print("Data generated and saved to restaurant_data.csv")
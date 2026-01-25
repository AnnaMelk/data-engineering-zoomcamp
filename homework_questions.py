#!/usr/bin/env python
# coding: utf-8
"""
Load green taxi parquet data and answer Questions 3-6
"""

import pandas as pd
from sqlalchemy import create_engine

def main():
    user = 'root'
    password = 'root'
    host = 'pgdatabase' 
    port = '5432'
    db = 'ny_taxi'
    engine = create_engine(f'postgresql://{user}:{password}@{host}:{port}/{db}')

    # Question 3
    print("QUESTION 3:")
    query = """
    SELECT COUNT(*) as trip_count
    FROM green_taxi_data
    WHERE lpep_pickup_datetime >= '2025-11-01'
      AND lpep_pickup_datetime < '2025-12-01'
      AND trip_distance <= 1.0;
    """
    result3 = pd.read_sql(query, con=engine)
    trip_count = result3['trip_count'].iloc[0]
    print(f"ANSWER: {trip_count:,} trips in November had a trip_distance of less than or equal to 1 mile")

    # Question 4
    print("QUESTION 4:")
    query4 = """
    SELECT 
        DATE(lpep_pickup_datetime) as pickup_day,
        MAX(trip_distance) as max_distance
    FROM green_taxi_data
    WHERE trip_distance < 100
    GROUP BY DATE(lpep_pickup_datetime)
    ORDER BY max_distance DESC
    LIMIT 1;
    """
    result4 = pd.read_sql(query4, con=engine)
    pickup_day = result4['pickup_day'].iloc[0]

    print(f"ANSWER: {pickup_day} was the pick up day with the longest trip distance (under 100 miles)")

    # Question 5
    print("QUESTION 5:")
    query5 = """
    SELECT 
        tz."Zone" as pickup_zone,
        SUM(gt.total_amount) as total_amount_sum
    FROM green_taxi_data gt
    JOIN taxi_zone_lookup tz ON gt."PULocationID" = tz."LocationID"
    WHERE DATE(gt.lpep_pickup_datetime) = '2025-11-18'
    GROUP BY tz."Zone"
    ORDER BY total_amount_sum DESC
    LIMIT 1;
    """
    result5 = pd.read_sql(query5, con=engine)
    pickup_zone = result5['pickup_zone'].iloc[0]
    print(f"ANSWER: {pickup_zone} was the pickup zone with the largest total_amount (sum of all trips) on November 18th, 2025")

    # Question 6
    print("QUESTION 6:")
    query6 = """
    SELECT 
        dropoff_tz."Zone" as dropoff_zone,
        MAX(gt.tip_amount) as max_tip
    FROM green_taxi_data gt
    JOIN taxi_zone_lookup pickup_tz ON gt."PULocationID" = pickup_tz."LocationID"
    JOIN taxi_zone_lookup dropoff_tz ON gt."DOLocationID" = dropoff_tz."LocationID"
    WHERE pickup_tz."Zone" = 'East Harlem North'
      AND gt.lpep_pickup_datetime >= '2025-11-01'
      AND gt.lpep_pickup_datetime < '2025-12-01'
    GROUP BY dropoff_tz."Zone"
    ORDER BY max_tip DESC
    LIMIT 1;
    """
    result6 = pd.read_sql(query6, con=engine)
    dropoff_zone = result6['dropoff_zone'].iloc[0]
    print(f"ANSWER: For the passengers picked up in the zone named \"East Harlem North\" in November 2025, the dropoff zone with max tip was {dropoff_zone}")


if __name__ == '__main__':
    main()

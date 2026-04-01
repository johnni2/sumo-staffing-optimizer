import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def run_model(wage=15, current_staff=7):
    sales_day = pd.read_csv("Sales by day.csv")
    time_day = pd.read_csv("Time of day (totals).csv")

    sales_day.columns = [col.strip().lower().replace(" ", "_") for col in sales_day.columns]
    time_day.columns = [col.strip().lower().replace(" ", "_") for col in time_day.columns]

    sales_day['date'] = pd.to_datetime(sales_day['yyyymmdd'], format='%Y%m%d')
    sales_day['day_of_week'] = sales_day['date'].dt.day_name()

    time_day['hour_label'] = time_day['hour_of_day'].apply(
        lambda x: f"{x%12 or 12} {'AM' if x < 12 else 'PM'}"
    )

    day_avg = sales_day.groupby('day_of_week')['net_sales'].mean()
    day_multiplier = day_avg / day_avg.mean()

    hour_pattern = time_day.set_index('hour_of_day')['net_sales']
    hour_pattern = hour_pattern / hour_pattern.mean()

    rows = []

    for day in day_multiplier.index:
        for _, row in time_day.iterrows():
            hour = row['hour_of_day']
            demand = hour_pattern[hour] * day_multiplier[day]

            rows.append({
                'day_of_week': day,
                'hour_of_day': hour,
                'hour_label': row['hour_label'],
                'estimated_demand': demand
            })

    model_df = pd.DataFrame(rows)

    model_df['demand_level'] = pd.qcut(model_df['estimated_demand'], 3, labels=['Low','Medium','High'])

    staff_map = {'Low': 2, 'Medium': 4, 'High': 6}
    model_df['recommended_staff'] = model_df['demand_level'].map(staff_map).astype(int)

    model_df['current_staff'] = 7
    model_df['current_cost'] = model_df['current_staff'] * wage
    model_df['optimized_cost'] = model_df['recommended_staff'] * wage
    model_df['cost_savings'] = model_df['current_cost'] - model_df['optimized_cost']

    daily_savings = model_df.groupby('day_of_week')['cost_savings'].sum()

    return daily_savings, model_df
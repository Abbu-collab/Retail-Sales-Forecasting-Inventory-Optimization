import pandas as pd
import numpy as np

def calculate_inventory(forecast_df):
    forecast = forecast_df['predicted_sales']

    lead_time = 5
    service_level = 1.65  # 95% service level

    demand_mean = np.mean(forecast)
    demand_std = np.std(forecast)

    safety_stock = service_level * demand_std * np.sqrt(lead_time)
    reorder_point = (demand_mean * lead_time) + safety_stock
    economic_order_qty = demand_mean * 10  # simplified EOQ logic

    return pd.DataFrame({
        "Metric": ["Demand Mean", "Safety Stock", "Reorder Point", "Order Quantity"],
        "Value": [demand_mean, safety_stock, reorder_point, economic_order_qty]
    })
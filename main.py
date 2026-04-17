from src.data_loader import load_data
from src.preprocessing import preprocess_data
from src.eda import perform_eda
from src.feature_engineering import create_features
from src.forecasting import train_model, forecast_future
from src.inventory import calculate_inventory
from src.visualization import plot_sales, plot_forecast

# Step 1: Load Data
df = load_data("data/retail_sales.csv")

# Step 2: Preprocess
df = preprocess_data(df)

# Step 3: EDA
perform_eda(df)

# Step 4: Feature Engineering
df = create_features(df)

# Step 5: Train Model
model = train_model(df)

# Step 6: Forecast Future Sales
forecast_df = forecast_future(model, df)

# Step 7: Inventory Optimization
inventory_df = calculate_inventory(forecast_df)

# Step 8: Visualization
plot_sales(df)
plot_forecast(forecast_df)

# Save Outputs
forecast_df.to_csv("outputs/forecast.csv", index=False)
inventory_df.to_csv("outputs/inventory.csv", index=False)

print("\n✅ Forecast & Inventory Generated Successfully!")
print(inventory_df)
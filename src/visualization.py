import matplotlib.pyplot as plt

def plot_sales(df):
    plt.figure()
    plt.plot(df['date'], df['sales'])
    plt.title("Actual Sales")
    plt.xlabel("Date")
    plt.ylabel("Sales")
    plt.savefig("images/actual_sales.png")
    plt.close()


def plot_forecast(forecast_df):
    plt.figure()
    plt.plot(forecast_df['date'], forecast_df['predicted_sales'])
    plt.title("Forecasted Sales")
    plt.xlabel("Date")
    plt.ylabel("Predicted Sales")
    plt.savefig("images/forecast_sales.png")
    plt.close()
import matplotlib.pyplot as plt
import seaborn as sns

def perform_eda(df):
    print("\n🔍 Basic Info:")
    print(df.info())

    print("\n📊 Summary Statistics:")
    print(df.describe())

    # Sales distribution
    plt.figure()
    sns.histplot(df['sales'], bins=30)
    plt.title("Sales Distribution")
    plt.savefig("images/sales_distribution.png")
    plt.close()

    # Sales over time
    plt.figure()
    plt.plot(df['date'], df['sales'])
    plt.title("Sales Trend Over Time")
    plt.savefig("images/sales_trend.png")
    plt.close()
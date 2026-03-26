import pandas as pd
import matplotlib.pyplot as plt
from model import train_model, predict_new

def load_data():
    df = pd.read_csv('data/sales_data.csv')
    print("Data Loaded Successfully!\n")
    return df

def analyze_data(df):
    print("First 5 rows:\n", df.head(), "\n")

    print("Basic Info:\n")
    print(df.info(), "\n")

    print("Summary Statistics:\n", df.describe(), "\n")

    print("Total sales by product:\n")
    print(df.groupby('product')['sales'].sum(), "\n")

    print("Total sales by location:\n")
    print(df.groupby('location')['sales'].sum(), "\n")

def visualize_data(df):
    product_sales = df.groupby('product')['sales'].sum()

    product_sales.plot(kind='bar')
    plt.title("Total Sales by Product")
    plt.xlabel("Product")
    plt.ylabel("Sales")
    plt.show()

if __name__ == "__main__":
    df = load_data()
    analyze_data(df)
    visualize_data(df)

    model = train_model(df)
    predict_new(model)


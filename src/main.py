from data_analysis import load_data, analyze_data, visualize_data
from model import train_model, predict_new

def main():
    df = load_data()
    analyze_data(df)
    visualize_data(df)

    model = train_model(df)
    predict_new(model)

if __name__ == "__main__":
    main()
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error


def train_model(df):
    print("Starting model training...")

    df = pd.get_dummies(df, columns=['product', 'location'])

    X = df.drop(['sales', 'date'], axis=1)
    y = df['sales']

    from sklearn.model_selection import train_test_split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # 🔹 Linear Regression
    lr_model = LinearRegression()
    lr_model.fit(X_train, y_train)
    lr_predictions = lr_model.predict(X_test)

    # 🔹 Random Forest
    rf_model = RandomForestRegressor(n_estimators=100)
    rf_model.fit(X_train, y_train)
    rf_predictions = rf_model.predict(X_test)

    from sklearn.metrics import mean_absolute_error

    lr_mae = mean_absolute_error(y_test, lr_predictions)
    rf_mae = mean_absolute_error(y_test, rf_predictions)

    print("\nModel Comparison:")
    print(f"Linear Regression MAE: {lr_mae}")
    print(f"Random Forest MAE: {rf_mae}")

    # Choose best model
    if rf_mae < lr_mae:
        print("\n✅ Random Forest is better")
        best_model = rf_model
    else:
        print("\n✅ Linear Regression is better")
        best_model = lr_model

    return best_model


def predict_new(model):
    print("\n--- New Prediction ---")

    product = input("Enter product (A/B): ")
    location = input("Enter location (Mumbai/Pune): ")

    # Create input dataframe
    input_df = pd.DataFrame({
        'product': [product],
        'location': [location]
    })

    # Convert to same format
    input_df = pd.get_dummies(input_df)

    # Align with training columns
    for col in model.feature_names_in_:
        if col not in input_df:
            input_df[col] = 0

    input_df = input_df[model.feature_names_in_]

    prediction = model.predict(input_df)

    print(f"Predicted Sales: {prediction[0]}")
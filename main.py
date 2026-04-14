from src.data_loader import load_data
from src.preprocess import preprocess_data
from src.train_model import train_model
from src.predict import make_predictions
from src.visualize import plot_results

data = load_data("data/sensor_data.csv")

X_train, X_test, y_train, y_test = preprocess_data(data)

model = train_model(X_train, y_train)

preds = make_predictions(model, X_test)
print(data.head())
print(data.describe())

plot_results(y_test, preds)
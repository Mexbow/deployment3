import pandas as pd
import joblib
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

df = pd.read_csv("houses.csv")

X = df[["area", "bedrooms", "age"]]
y = df["price"]                 

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

print("R2 on test data:", round(model.score(X_test, y_test), 3))

joblib.dump(model, "model.joblib")
print("Saved model.joblib")

"""Day 4: first sklearn model, LinearRegression on California housing."""

import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

df = fetch_california_housing(as_frame=True).frame 
y= df["MedHouseVal"]

def run(features,plot_file=None):
    x=df[features]
    X_train , X_test , y_train, y_test=train_test_split(
        x,y,test_size=0.2,random_state=42
    )

    model = LinearRegression()
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)


    print(features)
    print("  train R2:", round(model.score(X_train, y_train), 3))
    print("  test  R2:", round(model.score(X_test, y_test), 3))
    print("  coef:", model.coef_, " intercept:", model.intercept_)

    if plot_file:
        plt.figure()
        plt.scatter(y_test,y_pred,s=3,alpha=0.3)
        lo,hi=y_test.min(),y_test.max()
        plt.plot([lo, hi], [lo, hi], color="red", label="perfect prediction")
        plt.xlabel("Actual")
        plt.ylabel("Predicted")
        plt.title(f"Actual vs predicted: {features}")
        plt.legend()
        plt.savefig(plot_file, dpi=150)  
run(["MedInc"], "day-04/actual_vs_pred_1feature.png")

run(["MedInc", "HouseAge", "AveRooms"], "day-04/actual_vs_pred_3features.png")

plt.show()

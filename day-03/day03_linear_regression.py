"""Day 3: scatter MedInc vs house value, draw a line by eye, fit with polyfit."""

import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing

df=fetch_california_housing(as_frame=True).frame
x=df["MedInc"]
y=df["MedHouseVal"]

plt.scatter(x,y,s=2,alpha=0.3)
plt.xlabel("MedInc (x $10,000)")
plt.ylabel("MedHouseVal (x $100,000)")
plt.title("Income vs house value")

# 2) A line by eye: pick two points on the plot that look right
x1, y1 = 1, 1.0     # CHANGE these after looking at the scatter
x2, y2 = 9, 4.0     # CHANGE these too
eye_slope = (y2 - y1) / (x2 - x1)
eye_intercept = y1 - eye_slope * x1
xs = np.array([x.min(), x.max()])
plt.plot(xs, eye_slope * xs + eye_intercept, color="green", label="by eye")

# 3) The least-squares line from polyfit
slope, intercept = np.polyfit(x, y, 1)
plt.plot(xs, slope * xs + intercept, color="red", label="polyfit")

plt.legend()
print("by eye :", eye_slope, eye_intercept)
print("polyfit:", slope, intercept)
plt.savefig("day-03/scatter_fit.png", dpi=150)
plt.show()
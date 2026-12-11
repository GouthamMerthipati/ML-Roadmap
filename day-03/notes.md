# Day 3: Simple Linear Regression

## Idea
- Predicts a number (y) from **one** feature (x) using a straight line.
- Equation: `y = m·x + b`
  - **m (slope):** change in y for each +1 in x
  - **b (intercept):** predicted y when x = 0

## Residuals and the best line
- **Residual** = actual − predicted (the gap for one point).
- **Least squares:** the best line is the one with the smallest sum of squared residuals.
- Squaring stops positive and negative gaps from cancelling, and punishes big misses more.

## Code
```python
slope, intercept = np.polyfit(x, y, 1)   # returns [slope, intercept]
```

## My data: MedInc vs MedHouseVal
| | By eye | polyfit |
|---|---|---|
| Slope | | |
| Intercept | | |

- **Slope meaning:** each +1 in MedInc ($10,000 more income) goes with about +___ in house value (≈ $___).
- **Intercept meaning:** the line's value at income 0. It is only where the line crosses the axis, not a real prediction, because no block has an income near 0.

## What I noticed in the plot
1. The 20,000 sample just made the plot different some where above the residual and some were below the residual

![Scatter with fitted line](scatter_fit.png)

## Check question
**What do slope and intercept mean for this data?**
slope is the change in y with respect to x and is we change the y how much change we get in the x.
intercept is the value when the x=0
y=mx+c
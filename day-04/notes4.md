# Day 4: Your First sklearn Model

## What I did
- Split California housing 80/20 with `random_state=42`.
- Fitted `LinearRegression` on 1 feature (MedInc), then on 3 features.
- Plotted actual vs predicted for both.

## Code pattern
```python
model = LinearRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
model.score(X_test, y_test)
```

## My results
| Features | Train R² | Test R² |
|---|---|---|
| MedInc (1 feature) | | |
| MedInc, HouseAge, AveRooms (3 features) | | |

- More features helped by: ___
- What I noticed in the actual-vs-predicted plots: ___

![Actual vs predicted, 1 feature](actual_vs_pred_1feature.png)
![Actual vs predicted, 3 features](actual_vs_pred_3features.png)

## Check question
**What does `random_state` do?** (own words)
random state defines ud that the data is splitted into different set and the training is done by separating the data and splitting it to get the repetative data.

## Weekly checkpoint
Questions I could not answer:
i answered every question but i dont hink that i am accurate about the perfect definition of the question i somehow remembered the concept rather of perfection 
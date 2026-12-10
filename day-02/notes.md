# Day 2: The ML Workflow and the Data

## Workflow
data → clean → features → split → train → evaluate (repeat if the result is poor)

## Why we keep a test set
A model tested on its own training data can just memorize the answers.
The test set is unseen data, so it shows how the model does in real use.

## Dataset: California housing
- Each row is a block group (a small area), not a single house.
- 8 features, 1 target (`MedHouseVal`, in units of $100,000).
- Regression problem, because the output is a number.

| Column | Meaning |
|---|---|
| MedInc | Median income in the block (in tens of thousands of dollars) |
| HouseAge | Median house age |
| AveRooms | Average rooms per household |
| AveBedrms | Average bedrooms per household |
| Population | People living in the block |
| AveOccup | Average people per household |
| Latitude | Location (north-south) |
| Longitude | Location (east-west) |
import numpy as np
from sklearn.datasets import fetch_california_housing
from sklearn import datasets
housing = fetch_california_housing()
print(housing.data)
print(housing.target)

digits = datasets.load_digits()

print(digits.images[4])

eighth_item = np.ravel(digits.images[4])[7]

print(f"Eighth Item: {eighth_item}")

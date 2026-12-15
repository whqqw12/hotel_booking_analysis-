import numpy as np
from load_data import load_data

data = load_data("data/source.csv")
prices = np.array([float(row["adr"]) for row in data])

print("Размерность массива:", prices.shape)
print("Среднее значение:", round(np.mean(prices), 2))
print("Максимальное значение:", np.max(prices))

mask = prices > np.mean(prices)
print("Количество элементов выше среднего:", np.sum(mask))

matrix = np.array([
    [float(row["adr"]),
     int(row["stays_in_weekend_nights"]) + int(row["stays_in_week_nights"])]
     for row in data
])

print("Размерность двумерного массива:", matrix.shape)
print("Первые три строки:")
print(matrix[:3, :2])
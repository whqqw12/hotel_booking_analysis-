import matplotlib.pyplot as plt
from load_data import load_data
from analysis import filter_data, average_by_month, average_by_hotel

data = load_data("data/source.csv")
filtered_data = filter_data(data)

month_prices = average_by_month(filtered_data)
months = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]
x = []
y = []
for year in range(2015, 2018):
    for month in months:
        period = (year, month)
        if period in month_prices:
            x.append(f"{months.index(month) + 1:02d}.{year}")
            y.append(month_prices[period])

fig, ax = plt.subplots(figsize=(12, 6))
ax.plot(x, y, marker="o")
ax.set_title("Изменение средней суточной стоимости проживания")
ax.set_xlabel("Месяц и год")
ax.set_ylabel("Средняя стоимость в евро")
ax.tick_params(axis="x", labelrotation=45)
ax.grid(True)

fig.tight_layout()
fig.savefig("charts/monthly_prices.png")
hotel_prices = average_by_hotel(filtered_data)

fig, ax = plt.subplots(figsize=(8, 6))
ax.bar(hotel_prices.keys(), hotel_prices.values())
ax.set_title("Средняя суточная стоимость по типам отелей")
ax.set_xlabel("Тип отеля")
ax.set_ylabel("Средняя стоимость в евро")
ax.set_ylim(bottom=0)
ax.grid(axis="y")

fig.tight_layout()
fig.savefig("charts/hotel_prices.png")
prices = [float(row["adr"]) for row in filtered_data]
fig, ax = plt.subplots(figsize=(10, 6))
ax.hist(prices, bins=30, edgecolor="black")
ax.set_title("Распределение суточной стоимости проживания")
ax.set_xlabel("Суточная стоимость в евро")
ax.set_ylabel("Количество бронирований")

fig.tight_layout()
fig.savefig("charts/price_histogram.png")

nights = [
    int(row["stays_in_weekend_nights"]) +
    int(row["stays_in_week_nights"])
    for row in filtered_data
]
fig, ax = plt.subplots(figsize=(10, 6))
ax.scatter(nights, prices, alpha=0.2, s=10)
ax.set_title("Связь продолжительности проживания и суточной стоимости")
ax.set_xlabel("Количество ночей")
ax.set_ylabel("Суточная стоимость в евро")
ax.grid(True)

fig.tight_layout()
fig.savefig("charts/price_scatter.png")
plt.show()
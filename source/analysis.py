from load_data import load_data

def filter_data(data):
    result = []
    for row in data:
        nights = int(row["stays_in_weekend_nights"]) + int(row["stays_in_week_nights"])
        if int(row["is_canceled"]) == 0 and float(row["adr"]) > 0 and nights > 0:
            result.append(row)
    return result

def average_price(data):
    total = 0
    for row in data:
        total += float(row["adr"])
    return total / len(data)

def average_by_hotel(data):
    groups = {}
    for row in data:
        hotel = row["hotel"]
        if hotel not in groups:
            groups[hotel] = []
        groups[hotel].append(float(row["adr"]))
    result = {}
    for hotel in groups:
        result[hotel] = sum(groups[hotel]) / len(groups[hotel])
    return result

def average_by_month(data):
    groups = {}
    for row in data:
        year = int(row["arrival_date_year"])
        month = row["arrival_date_month"]
        period = (year, month)
        if period not in groups:
            groups[period] = []
        groups[period].append(float(row["adr"]))
    result = {}
    for period in groups:
        result[period] = sum(groups[period]) / len(groups[period])
    return result

data = load_data("data/source.csv")
filtered_data = filter_data(data)

print("Количество строк:", len(data))
print("Количество бронирований для анализа:", len(filtered_data))
print("Средняя суточная стоимость:", round(average_price(filtered_data), 2))

hotel_prices = average_by_hotel(filtered_data)
print("Средняя стоимость по типам отелей:")

for hotel in hotel_prices:
    print(hotel, round(hotel_prices[hotel], 2))

max_hotel = max(hotel_prices, key=hotel_prices.get)
print("Самый дорогой тип отеля:", max_hotel)

difference = hotel_prices["City Hotel"] - hotel_prices["Resort Hotel"]
print("Разница в средней стоимости:", round(difference, 2))

month_prices = average_by_month(filtered_data)
months = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

print("Средняя стоимость по месяцам:")
for year in range(2015, 2018):
    for month in months:
        period = (year, month)
        if period in month_prices:
            print(year, month, round(month_prices[period], 2))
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

data = load_data("data/source.csv")
filtered_data = filter_data(data)

print("Количество строк:", len(data))
print("Количество бронирований для анализа:", len(filtered_data))
print("Средняя суточная стоимость:", round(average_price(filtered_data), 2))
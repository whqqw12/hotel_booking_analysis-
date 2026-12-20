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

def average_stay_cost(data):
    total = 0
    for row in data:
        nights = int(row["stays_in_weekend_nights"]) + int(row["stays_in_week_nights"])
        cost = float(row["adr"]) * nights
        total += cost
    return total / len(data)

if __name__ == "__main__":
    data = load_data("data/source.csv")
    filtered_data = filter_data(data)

    answers = []

    answers.append(f"Количество строк: {len(data)}")
    answers.append(f"Количество бронирований для анализа: {len(filtered_data)}")
    answers.append(f"Средняя суточная стоимость: {average_price(filtered_data):.2f}")

    hotel_prices = average_by_hotel(filtered_data)
    answers.append("Средняя стоимость по типам отелей:")

    for hotel in hotel_prices:
        answers.append(f"{hotel}: {hotel_prices[hotel]:.2f}")

    max_hotel = max(hotel_prices, key=hotel_prices.get)
    answers.append(f"Самый дорогой тип отеля: {max_hotel}")

    difference = hotel_prices["City Hotel"] - hotel_prices["Resort Hotel"]
    answers.append(f"Разница в средней стоимости: {difference:.2f}")
    month_prices = average_by_month(filtered_data)

    months = [
        "January", "February", "March", "April",
        "May", "June", "July", "August",
        "September", "October", "November", "December"
    ]
    answers.append("Средняя стоимость по месяцам:")

    for year in range(2015, 2018):
        for month in months:
            period = (year, month)
            if period in month_prices:
                answers.append(f"{year} {month}: {month_prices[period]:.2f}")

    answers.append(f"Средняя стоимость всего проживания: {average_stay_cost(filtered_data):.2f}")

    for answer in answers:
        print(answer)
    with open("result/answers.txt", "w", encoding="utf-8") as file:
        for answer in answers:
            file.write(answer + "\n")
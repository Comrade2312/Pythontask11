import csv

with open("Продукты.csv", 'w', encoding="utf-8", newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Продукты", "Количество", "Цена"])
    writer.writerow(["Молоко", "2", "80"])
    writer.writerow(["Сыр", "1", "500"])
    writer.writerow(["Хлеб", "2", "70"])

with open("Продукты.csv", 'r', encoding="utf-8") as file:
    reader = csv.DictReader(file)
    total = 0

    print("Нужно купить:")
    for row in reader:
        product = row["Продукты"]
        count = int(row["Количество"])
        money = int(row["Цена"])
        total = total + (count * money)
        print(f"{product} {count} шт. {money} руб.")
    print(f"Итоговая сумма: {total}")

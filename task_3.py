import csv

with open('resource/products.csv', 'r', encoding='utf-8') as f:
    lines = f.readlines()

product = ["Сыр", 300, 15]
with open('resource/products.csv', 'a', encoding='utf-8', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(product)

found_product = []
search_product = "Молоко"
for line in lines:
    line = line.strip().split(',')
    if search_product in line[0]:
        found_product.append(f"{line[0], line[1], line[2]}")
    price = line[1]
    quantity = line[2]
    summa = int(price) * int(quantity)
    print(summa)

if found_product:
    print(*found_product)
else:
    print(f"Продукт '{search_product}' не найден.")
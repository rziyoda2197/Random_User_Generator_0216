import random

names = ["Ali", "Vali", "Sardor", "Aziza"]
cities = ["Tashkent", "Samarkand", "Bukhara"]

for _ in range(5):
    print({
        "name": random.choice(names),
        "age": random.randint(18,40),
        "city": random.choice(cities)
    })

import math

a = int(input("Введіть перше число a: "))
b = int(input("Введіть друге число b: "))

print("Сума:", a + b)

print("Різниця:", a - b)

print("Добуток:", a * b)

print("Середнє арифметичне:", (a + b) / 2)

if a * b >= 0:
    print("Середнє геометричне:", math.sqrt(a * b))
else:
    print("Середнє геометричне: не існує (добуток від’ємний)")

print("Відстань:", abs(a - b))

print("Максимум:", max(a, b))

print("Мінімум:", min(a, b))

print("Сума квадратів:", a**2 + b**2)

print("Квадрат суми:", (a + b)**2)

print("a^b:", a**b)
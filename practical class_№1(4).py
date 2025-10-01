import math

a = float(input("Введіть a: "))
b = float(input("Введіть b: "))
c = float(input("Введіть c: "))

D = b**2 - 4*a*c #Дискримінант

if D < 0:
    print("Рівняння не має дійсних коренів")
elif D == 0:
    x = -b / (2*a)
    print(f"Рівняння має один корінь: {x:.2f}")
else:
    x1 = (-b + math.sqrt(D)) / (2*a)
    x2 = (-b - math.sqrt(D)) / (2*a)
    print(f"Корінь 1: {x1:.2f}")
    print(f"Корінь 2: {x2:.2f}")
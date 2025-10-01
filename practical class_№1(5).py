import math

# Формула 1: s = s0 + v0*t + 1/2*g*t^2
print("Формула 1: s = s0 + v0*t + 1/2*g*t^2")
s0 = float(input("Введіть s0: "))
v0 = float(input("Введіть v0: "))
t = float(input("Введіть t: "))
g = float(input("Введіть g: "))
s = s0 + v0*t + 0.5*g*t**2
print("s =", s)
print()

# Формула 2: FV = PV * (1 + INT/100)^YRS
print("Формула 2: FV = PV * (1 + INT/100)^YRS")
PV = float(input("Введіть PV: "))
INT = float(input("Введіть INT (%): "))
YRS = float(input("Введіть YRS: "))
FV = PV * (1 + INT/100)**YRS
print("FV =", FV)
print()

# Формула 3: G = 4 * pi^2 * a^3 / (p^2 * (m1 + m2))
print("Формула 3: G = 4 * pi^2 * a^3 / (p^2 * (m1 + m2))")
a = float(input("Введіть a: "))
p = float(input("Введіть p: "))
m1 = float(input("Введіть m1: "))
m2 = float(input("Введіть m2: "))
G = 4 * math.pi**2 * a**3 / (p**2 * (m1 + m2))
print("G =", G)
print()

# Формула 4: c = sqrt(a^2 + b^2 - 2*a*b*cos(y))
print("Формула 4: c = sqrt(a^2 + b^2 - 2*a*b*cos(y))")
a_side = float(input("Введіть a: "))
b_side = float(input("Введіть b: "))
y_deg = float(input("Введіть кут y (в градусах): "))
y_rad = math.radians(y_deg)  # перетворюємо градуси у радіани
c = math.sqrt(a_side**2 + b_side**2 - 2*a_side*b_side*math.cos(y_rad))
print("c =", c)

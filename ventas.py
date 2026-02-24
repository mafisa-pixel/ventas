import matplotlib.pyplot as plt

dias = [1, 2, 3, 4, 5]
ventas = [100, 150, 120, 180, 200]

plt.plot(dias, ventas)
plt.title("Ventas por día")
plt.xlabel("Días")
plt.ylabel("Ventas")
plt.show()
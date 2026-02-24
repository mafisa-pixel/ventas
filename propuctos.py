import matplotlib.pyplot as plt

productos = ["Pan", "Leche", "Huevos"]
ventas = [50, 80, 30]

plt.bar(productos, ventas)
plt.title("Ventas por producto")
plt.xlabel("Producto")
plt.ylabel("Ventas")
plt.show()
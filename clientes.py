import matplotlib.pyplot as plt

porcentajes = [40, 30, 25]
etiquetas = ["Niños", "Jóvenes", "Adultos"]

plt.figure()
plt.pie(porcentajes, labels=etiquetas, autopc="%1.1f%%", startangle=90)
plt.title("Clientes por edad")
plt.axis("equal")
plt.show()
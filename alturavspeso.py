import matplotlib.pyplot as plt

altura = [150, 160, 170, 180]
peso = [50, 60, 70, 80]

plt.figure()
plt.scatter(altura, peso)
plt.title("Altura vs Peso")
plt.xlabel("Altura (cm)")
plt.ylabel("Peso (kg)")
plt.grid(True)
plt.show()
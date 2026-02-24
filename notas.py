import matplotlib.pyplot as plt

notas = [2,3,4,5,3,4,4,5,2,3,4,5,5,4,3]

plt.figure()
plt.hist(notas, bins=5)
plt.title("Distribución de notas")
plt.xlabel("Notas")
plt.ylabel("Frecuencia")
plt.grid(True)
plt.show()
import matplotlib.pyplot as plt

meses = [1, 2, 4, 5]
ventas_2024 = [100, 120, 130, 150, 170]
ventas_2025 = [110, 140, 160, 180, 200]

plt.figure()
plt.plot(meses, ventas_2024, marker="o")
plt.plot(meses, ventas_2025, marker="s")
plt.title("Comparación de ventas")
plt.xlabel("Ventas")
plt.legendl(["2024", "2025"])
plt.grid(True)
plt.show()
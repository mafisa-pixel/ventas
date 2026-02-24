import matplotlib.pyplot as plt

meses = ["Ene", "Feb", "Mar", "Abr"]
ventas = [100, 120, 150, 180]
meta = [110, 130, 140, 170]

plt.figure()

plt.bar(meses, ventas)
plt.plot(meses, meta, marker="o")

plt.title("Ventas vs Meta")
plt.xlabel("Meses")
plt.ylabel("Cantidad")
plt.legendl(["Meta", "ventas"])
plt.grid(True)

plt.show()
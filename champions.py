import numpy as np
import matplotlib.pyplot as plt

# Leer el nombre de los equipos
equipos = np.loadtxt(
    "equiposChampions.csv",
    delimiter=",",
    skiprows=1,
    usecols=0,
    dtype=str
)

# Leer los datos numericos
datos = np.loadtxt(
    "equiposChampions.csv",
    delimiter=",",
    skiprows=1,
    usecols=(2, 3, 4, 5, 6),
    dtype=int
)

# Calcular los puntos
puntos = datos[:, 0] * 3 + datos[:, 1]

# Calcular la diferencia de goles
diferencia = datos[:, 3] - datos[:, 4]

# Guardar los resultados
with open("tabla_posiciones.csv", "w", encoding="utf-8") as archivo:
    archivo.write("Equipo,Puntos,Diferencia de goles\n")

    for i in range(len(equipos)):
        archivo.write(f"{equipos[i]},{puntos[i]},{diferencia[i]}\n")

# Crear la grafica de barras
plt.figure(figsize=(14, 7))
plt.bar(equipos, puntos, color="royalblue")

plt.title("Puntos obtenidos por equipos - Champions League")
plt.xlabel("Equipos")
plt.ylabel("Puntos")
plt.xticks(rotation=90)

plt.tight_layout()

# Guardar la grafica
plt.savefig("grafica.png")

# Mostrar la grafica
plt.show()
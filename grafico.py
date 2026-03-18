# ------------------------------
# Medición de tiempos
# ------------------------------
rangos = [50000, 100000, 150000, 200000, 250000]
tiempos = []

for MAX in rangos:
    inicio = time.perf_counter()
    resultado = amigos(MAX)
    fin = time.perf_counter()
    tiempos.append(fin - inicio)
    print(f"MAX={MAX}, tiempo={fin-inicio:.4f}s, cantidad de pares={len(resultado)}")

# ------------------------------
# Ajuste de línea de tendencia O(MAX log MAX)
# ------------------------------
X = np.array([MAX * math.log(MAX) for MAX in rangos])
Y = np.array(tiempos)

# Ajuste lineal sin intercepto: Y ≈ factor * X
factor = np.sum(X * Y) / np.sum(X**2)
tendencia = factor * X


# ------------------------------
# Graficar resultados
# ------------------------------
plt.plot(rangos, tiempos, marker="o", color="blue", linestyle="--", label="Tiempos medidos")
plt.plot(rangos, tendencia, marker="x", color="red", linestyle="-", label="Tendencia O(MAX log MAX)")

plt.title("Tiempo de ejecución del algoritmo de números amigos")
plt.xlabel("Máximo número (MAX)")
plt.ylabel("Tiempo (segundos)")
plt.grid(True)
plt.legend()

# Guardar gráficos para informe
plt.savefig("tiempos_ejecucion_con_tendencia.png")
plt.savefig("tiempos_ejecucion_con_tendencia.pdf")

plt.show()



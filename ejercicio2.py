# Ejercicio 2: Análisis de Ventas Semanales
# Captura ventas de 7 días en una lista y calcula total, promedio y mayor venta
ventas = []  # Lista para guardar las ventas

# Ciclo for para pedir las ventas de 7 días
for dia in range(1, 8):
    venta = float(input(f"Venta del día {dia}: $"))
    ventas.append(venta)

# Cálculos con funciones integradas
total = sum(ventas)
promedio = total / len(ventas)
mayor_venta = max(ventas)

# Contar días con ventas mayores a $5000 con if
dias_mayores = 0
for venta in ventas:
    if venta > 5000:
        dias_mayores += 1

# Mostrar resultados
print("\n--- RESULTADOS ---")
print(f"Venta total: ${total}")
print(f"Promedio diario: ${promedio}")
print(f"Mayor venta: ${mayor_venta}")
print(f"Días con ventas mayores a $5,000: {dias_mayores}")
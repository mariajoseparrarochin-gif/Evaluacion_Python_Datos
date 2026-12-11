# Ejercicio 3: Análisis de Temperaturas y Alerta Climática
# Captura 10 temperaturas y las clasifica en Frío, Normal y Calor extremo
temperaturas = []  # Lista para guardar temperaturas

# Contadores por categoría
frios = 0
normales = 0
calor_extremo = 0

# Ciclo for para capturar 10 días
for dia in range(1, 11):
    temp = float(input(f"Temperatura del día {dia} (°C): "))
    temperaturas.append(temp)

    # Clasificación con if - elif - else
    if temp < 15:
        print(f"Día {dia}: {temp}°C - Frío")
        frios += 1
    elif temp <= 30:
        print(f"Día {dia}: {temp}°C - Normal")
        normales += 1
    else:
        print(f"Día {dia}: {temp}°C - Calor extremo")
        calor_extremo += 1

# Cálculos
promedio = sum(temperaturas) / len(temperaturas)
maxima = max(temperaturas)
minima = min(temperaturas)

# Mostrar resultados
print("\n--- RESULTADOS ---")
print(f"Promedio: {promedio:.1f} °C")
print(f"Máxima: {maxima} °C")
print(f"Mínima: {minima} °C")
print(f"Días fríos: {frios}")
print(f"Días normales: {normales}")
print(f"Días de calor extremo: {calor_extremo}")
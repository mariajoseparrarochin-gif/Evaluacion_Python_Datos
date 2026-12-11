# Ejercicio 1: Análisis de Calificaciones
# Solicita calificaciones y calcula promedio, mayor, menor, aprobados y reprobados

# Solicitamos la cantidad de estudiantes
cantidad = int(input("¿Cuántos estudiantes hay? "))

# Variables: acumulador para la suma y contadores
suma = 0
aprobados = 0
reprobados = 0
mayor = 0
menor = 10

# Ciclo for para capturar cada calificación
for i in range(1, cantidad + 1):
    cal = float(input(f"Calificación del estudiante {i}: "))
    suma += cal  # Acumulador

    # Determinar mayor y menor
    if cal > mayor:
        mayor = cal
    if cal < menor:
        menor = cal

    # Contar aprobados y reprobados con if-else
    if cal >= 7:
        aprobados += 1
    else:
        reprobados += 1

# Calcular promedio
promedio = suma / cantidad

# Mostrar resultados organizados
print("\n--- RESULTADOS ---")
print(f"Promedio del grupo: {promedio}")
print(f"Calificación más alta: {mayor}")
print(f"Calificación más baja: {menor}")
print(f"Aprobados: {aprobados}")
print(f"Reprobados: {reprobados}")
# ====================================================
# Programa: Control de horas laborales
# Autor: Vanessa Stefanía Santacruz Maigual
# Curso: Fundamentos de Programación
# ====================================================

# Matriz con empleados y horas trabajadas
recursos = [
    ["Carlos", 8, 9, 8, 10, 9],
    ["Ana", 7, 8, 7, 8, 7],
    ["Luis", 9, 9, 10, 8, 9],
    ["María", 6, 7, 8, 7, 6]
]

# Función para calcular el total de horas
def calcular_horas(horas):
    return sum(horas)

# Mostrar encabezado
print("====================================")
print(" CONTROL DE HORAS SEMANALES ")
print("====================================")

# Recorrer la matriz
for recurso in recursos:

    # Obtener nombre
    nombre = recurso[0]

    # Obtener horas trabajadas
    horas = recurso[1:]

    # Calcular total
    total = calcular_horas(horas)

    # Clasificación de jornada
    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    # Mostrar resultados
    print(f"Empleado: {nombre}")
    print(f"Total de horas: {total}")
    print(f"Clasificación: {clasificacion}")
    print("------------------------------------")
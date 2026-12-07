# Fase 5 - Fundamentos de Programacion
# Problema 5: Calculo de horas trabajadas y clasificacion de jornada laboral

# Cada fila contiene: nombre del recurso y horas trabajadas de lunes a viernes.
recursos = [
    ["Ana", 8, 8, 8, 8, 10],
    ["Carlos", 8, 8, 8, 8, 8],
    ["Maria", 7, 8, 8, 7, 8],
    ["Andres", 9, 9, 9, 9, 9]
]


def calcular_jornada(recurso):
    """Calcula las horas semanales y clasifica la jornada laboral."""
    total_horas = sum(recurso[1:])

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total_horas, clasificacion


def mostrar_informe(matriz_recursos):
    """Muestra el nombre, total semanal y clasificacion de cada recurso."""
    print("INFORME DE HORAS TRABAJADAS")
    print("-" * 55)

    for recurso in matriz_recursos:
        total, clasificacion = calcular_jornada(recurso)
        print(f"Nombre: {recurso[0]}")
        print(f"Total de horas semanales: {total}")
        print(f"Clasificacion: {clasificacion}")
        print("-" * 55)


if __name__ == "__main__":
    mostrar_informe(recursos)

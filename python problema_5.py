def calcular_jornada(horas: list[float]) -> tuple[float, str]:
    """Calcula el total de horas semanales y clasifica la jornada."""
    total = sum(horas)
    jornada = "Sobretiempo" if total > 40 else "Horario estándar"
    return total, jornada


def mostrar_resultados(matriz: list[list]) -> None:
    """Muestra el nombre, total de horas y clasificación de cada recurso."""
    print("RESULTADO DE JORNADA LABORAL SEMANAL")
    print("-" * 55)
    for fila in matriz:
        nombre = fila[0]
        horas_semana = fila[1:]
        total, jornada = calcular_jornada(horas_semana)
        print(f"Recurso: {nombre} | Total: {total:.1f} h | Clasificación: {jornada}")


def main() -> None:
    # [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    recursos = [
        ["Laura Gómez", 8.0, 8.5, 8.0, 9.0, 8.0],
        ["Carlos Ruiz", 9.0, 9.0, 8.5, 8.0, 7.5],
        ["Diana Pérez", 8.0, 8.0, 8.0, 8.0, 8.0],
        ["Mateo Silva", 7.5, 8.0, 8.0, 7.0, 6.5],
    ]
    mostrar_resultados(recursos)


if __name__ == "__main__":
    main()

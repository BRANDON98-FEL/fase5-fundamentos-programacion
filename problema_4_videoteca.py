# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programacion
# Fase 5 - Evaluacion Final POA
# Grupo: 213022_750
# Estudiante: Brandon Felipe Ceron Pasaje
# Problema 4: Videoteca digital

# Matriz: [Titulo, Anio de lanzamiento, Calificacion, Genero]
videoteca = [
    ["El origen", 2010, 8.8, "Ciencia ficcion"],
    ["Interestelar", 2014, 8.7, "Ciencia ficcion"],
    ["Coco", 2017, 8.4, "Animacion"],
    ["Parasitos", 2019, 8.5, "Drama"],
    ["Dune", 2021, 8.0, "Ciencia ficcion"],
    ["Avatar: El camino del agua", 2022, 7.6, "Aventura"],
    ["Spider-Man: Cruzando el multiverso", 2023, 8.6, "Animacion"],
    ["Oppenheimer", 2023, 8.3, "Drama"],
    ["Barbie", 2023, 6.9, "Comedia"],
    ["El viaje de Chihiro", 2001, 8.6, "Animacion"]
]

# Criterios definidos para el ejercicio
CALIFICACION_MINIMA = 8.0
ANIO_MINIMO = 2015


def contar_titulos_destacados(matriz, calificacion_minima, anio_minimo):
    """Cuenta los titulos que cumplen simultaneamente ambos criterios."""
    cantidad = 0

    for titulo in matriz:
        anio_lanzamiento = titulo[1]
        calificacion = titulo[2]

        if calificacion >= calificacion_minima and anio_lanzamiento >= anio_minimo:
            cantidad += 1

    return cantidad


def mostrar_resultado(matriz, calificacion_minima, anio_minimo):
    """Muestra los criterios y el total de titulos que los cumplen."""
    print("=" * 62)
    print("           INFORME DE VIDEOTECA DIGITAL")
    print("=" * 62)
    print(f"Calificacion minima: {calificacion_minima}")
    print(f"Anio minimo de lanzamiento: {anio_minimo}")
    print("-" * 62)
    print("Titulos que cumplen ambos criterios:")

    encontrados = 0
    for titulo in matriz:
        nombre = titulo[0]
        anio = titulo[1]
        calificacion = titulo[2]

        if calificacion >= calificacion_minima and anio >= anio_minimo:
            encontrados += 1
            print(f"- {nombre} | Anio: {anio} | Calificacion: {calificacion:.1f}")

    total = contar_titulos_destacados(
        matriz, calificacion_minima, anio_minimo
    )

    print("-" * 62)
    print(f"Total de titulos que cumplen los criterios: {total}")
    print("=" * 62)


# Ejecucion principal del programa
if __name__ == "__main__":
    mostrar_resultado(videoteca, CALIFICACION_MINIMA, ANIO_MINIMO)

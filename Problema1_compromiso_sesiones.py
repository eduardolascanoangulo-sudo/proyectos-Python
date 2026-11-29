# Problema 1: Evaluación del nivel de compromiso de sesiones de clientes
# Curso: Fundamentos de Programación - UNAD
# Código del curso: 213022

# Matriz de sesiones: [ID del cliente, duración en segundos, número de clics]
sesiones = [
    ["C001", 240, 12],
    ["C002", 45, 5],
    ["C003", 120, 2],
    ["C004", 120, 6],
    ["C005", 180, 9],
    ["C006", 200, 8],
    ["C007", 60, 3],
    ["C008", 181, 9]
]


def clasificar_compromiso(duracion, clics):
    """Clasifica el compromiso de una sesión según su duración y sus clics."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(matriz_sesiones):
    """Recorre la matriz y muestra el ID y la clasificación de cada cliente."""
    print("INFORME DE NIVEL DE COMPROMISO")
    print("-" * 42)
    print(f"{'ID DEL CLIENTE':<20}{'CLASIFICACIÓN':<15}")
    print("-" * 42)

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<20}{nivel:<15}")

    print("-" * 42)


if __name__ == "__main__":
    generar_informe(sesiones)

import unicodedata


def normalizar(texto: str) -> str:
    """Normaliza texto: minúsculas y elimina tildes."""
    texto = texto.strip().lower()
    texto = ''.join(
        ch for ch in unicodedata.normalize("NFD", texto)
        if unicodedata.category(ch) != "Mn"
    )
    return texto


def leer_numero(mensaje: str) -> float:
    """Lee un número y maneja errores de conversión."""
    while True:
        raw = input(mensaje)
        try:
            return float(raw)
        except ValueError:
            print("Entrada no válida. Ingresa un número, por ejemplo: 3, 3.5, -2")


def calcular(operacion: str, a: float, b: float) -> float | None:
    op = normalizar(operacion)

    if op in ("salir",):
        return None
    if op in ("suma", "+"):
        return a + b
    if op in ("resta", "-"):
        return a - b
    if op in ("multiplicacion", "*", "x"):
        return a * b
    if op in ("division", "/", "div"):
        if b == 0:
            print("Error: no se puede dividir entre 0.")
            return None
        return a / b

    print("Operación no reconocida. Usa: suma, resta, multiplicacion, division (o + - * /).")
    return None


def main() -> None:
    print("Calculadora: escribe la operación y dos números. Escribe 'salir' para terminar.")
    while True:
        operacion = input("Operación (suma, resta, multiplicacion, division) o 'salir': ")
        if normalizar(operacion) == "salir":
            print("Hasta luego.")
            break

        a = leer_numero("Primer número: ")
        b = leer_numero("Segundo número: ")

        resultado = calcular(operacion, a, b)
        if resultado is not None:
            # Mostrar entero si cae exacto como entero (ej. 2.0 -> 2)
            if resultado.is_integer():
                resultado = int(resultado)
            print(f"Resultado: {resultado}")


if __name__ == "__main__":
    main()
# Eres libre de usar tu imaginación aquí
# Imprime aquí mensajes en pantalla que guien a un usuario a usar tu sistema de
# recomendaciones.

# En este archivo debes mandar llamar a los dos módulos:
#    libros y recomendaciones
# ya que los necesitaras para darle respuestas al usuario.

# Debes darle un mensaje al usuario con respecto a lo que hace tu programa.
# Debes preguntar si desea un resumen de palabras de un libro o si desea
# recomendaciones de libros en base a un libro que le haya gustado.
# Debes mostrar una lista con índices y nombres de los libros.

# Si desea un resumen debes preguntarle de qué libro (que te de el índice
# correspondiente) y cuantas palabras desea y despues imprimir la información
# con un formato bonito.

# Si desea recomendaciones de libro: pregúntale que libro le gusta (que te de
# un índice de acuerdo a la lista que le presentaste) y despues le preguntas
# cuantos libros quiere que le recomiendes. Posteriormente, le muestras los
# nombres de los libros recomendados con un buen formato.

from libros import crear_lista_libros_ingles
from recomendaciones import Recomendador


def mostrar_encabezado() -> None:
    """
    Muestra el encabezado principal.
    """

    print("\n" + "=" * 45)
    print("           READWISE")
    print(" Sistema de Recomendación de Libros")
    print("=" * 45)


def mostrar_menu() -> None:
    """
    Muestra las opciones disponibles.
    """

    print("\n1. Resumen de un libro")
    print("2. Recomendar libros similares")
    print("3. Salir")


def main() -> None:

    libros = crear_lista_libros_ingles("Books")

    recomendador = Recomendador(libros)

    recomendador.set_pesos()

    while True:

        mostrar_encabezado()

        mostrar_menu()

        opcion = input(
            "\nSeleccione una opción: "
        )

        if opcion == "1":

            print("\nLIBROS DISPONIBLES\n")

            recomendador.mostrar_libros()

            try:

                idx_libro = int(
                    input(
                        "\nSeleccione el índice del libro: "
                    )
                )

                num_palabras = int(
                    input(
                        "¿Cuántas palabras desea mostrar?: "
                    )
                )

                resumen = recomendador.resumen(
                    idx_libro,
                    num_palabras
                )

                print(
                    "\nPalabras más representativas:\n"
                )

                for indice, dato in enumerate(
                    resumen,
                    start=1
                ):

                    palabra, peso = dato

                    print(
                        f"{indice}. "
                        f"{palabra:<15} "
                        f"-> {peso}"
                    )

            except Exception:

                print(
                    "\nEntrada inválida."
                )

        elif opcion == "2":

            print("\nLIBROS DISPONIBLES\n")

            recomendador.mostrar_libros()

            try:

                idx_libro = int(
                    input(
                        "\nSeleccione el índice del libro favorito: "
                    )
                )

                num_libros = int(
                    input(
                        "¿Cuántas recomendaciones desea?: "
                    )
                )

                recomendaciones = (
                    recomendador.libros_similares(
                        idx_libro,
                        num_libros
                    )
                )

                print(
                    "\nLibros recomendados:\n"
                )

                for indice, dato in enumerate(
                    recomendaciones,
                    start=1
                ):

                    nombre, similitud = dato

                    print(
                        f"{indice}. "
                        f"{nombre:<20} "
                        f"-> Similitud: {similitud}"
                    )

            except Exception:

                print(
                    "\nEntrada inválida."
                )

        elif opcion == "3":

            print(
                "\nGracias por utilizar READWISE."
            )

            break

        else:

            print(
                "\nOpción no válida."
            )


if __name__ == "__main__":
    main()
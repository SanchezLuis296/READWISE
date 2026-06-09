import math

class Recomendador:
    def __init__(self, libros) -> None:
        """
        libros: lista con instancias de tipo `Libro`
        """
        self.libros = libros
        self._pesos = None  # Se calcularan con un setter (ver `set_pesos`)

    def set_pesos(self) -> None:
        """Calcula los pesos del algorítmo TF-IDF requeridos para las
        recomendaciones y los guarda en `self._pesos`

        """
        frecuencias_libros = []

        for libro in self.libros:

            frecuencias = libro.preprocesar_libro()

            frecuencias_libros.append(
                frecuencias
            )

        n_documentos = len(
            frecuencias_libros
        )

        df = {}

        for frecuencias in frecuencias_libros:

            for palabra in frecuencias:

                if palabra in df:

                    df[palabra] += 1

                else:

                    df[palabra] = 1

        idf = {}

        for palabra in df:

            idf[palabra] = math.log(
                1 + (
                    n_documentos /
                    df[palabra]
                )
            )

        pesos = []

        for frecuencias in frecuencias_libros:

            total_palabras = sum(
                frecuencias.values()
            )

            tfidf = {}

            for palabra in frecuencias:

                tf = (
                    frecuencias[palabra]
                    /
                    total_palabras
                )

                tfidf[palabra] = tf * idf[palabra]

            pesos.append(
                tfidf
            )

        self._pesos = pesos

    def get_pesos(self) -> list[dict[str, float]]:
        """Regresa los pesos calculados"""
        return self._pesos

    def _producto_punto(self, idx_1:int, idx_2:int) -> float:
        """Producto punto entre los libros con índices idx_1 y idx_2."""
        if self._pesos is None:

            self.set_pesos()

        libro_1 = self._pesos[idx_1]

        libro_2 = self._pesos[idx_2]

        producto = 0

        for palabra in libro_1:

            if palabra in libro_2:

                producto += (
                    libro_1[palabra]
                    *
                    libro_2[palabra]
                )

        return producto

    def _similitud(self, idx_1: int, idx_2: int) -> float:
        """Similitud entre los libros con índices idx_1 y idx_2 de acuerdo al
        coseno del ángulo que forman sus vectores.

        """
        if self._pesos is None:

            self.set_pesos()

        producto = self._producto_punto(
            idx_1,
            idx_2
        )

        libro_1 = self._pesos[idx_1]

        libro_2 = self._pesos[idx_2]

        suma_1 = 0

        for peso in libro_1.values():

            suma_1 += peso ** 2

        suma_2 = 0

        for peso in libro_2.values():

            suma_2 += peso ** 2

        norma_1 = math.sqrt(
            suma_1
        )

        norma_2 = math.sqrt(
            suma_2
        )
        
        if norma_1 == 0 or norma_2 == 0:
            return 0

        similitud = producto / (
            norma_1 * norma_2
        )

        return round(
            similitud,
            6
        )

    def mostrar_libros(self) -> None:
        """Mostrarle al usuario el índice y nombre para cada libro de acuerdo a
        nuestra lista de libros `self.libros`.

        """
        for indice, libro in enumerate(
            self.libros
        ):

            print(f"{indice} - {libro.name}")

    def resumen(self, idx_libro: int, num_palabras: int) -> list[tuple[str, float]]:
        """Regresa una lista con las palabras más representativas de un libro
        de acuerdo a los pesos.
        idx_libro: índice del libro cuyo resumen deseamos.
        num_palabras: número de palabras en el resumen.

        """
        if self._pesos is None:

            self.set_pesos()

        pesos_libro = self._pesos[idx_libro]

        palabras_ordenadas = sorted(
            pesos_libro.items(),
            key=lambda elemento: elemento[1],
            reverse=True
        )

        return palabras_ordenadas[
            :num_palabras
        ]

    def libros_similares(self, idx_libro: int, num_libros: int) -> list[tuple[str, float]]:
        """Regresa una lista con los libros más parecidos a un libro dado.
        idx_libro: índice del libro a partir del cual quiero recomendaciones.
        num_libros: número de libros en mi recomendación.
        """
        similitudes = []

        for indice in range(
            len(self.libros)
        ):

            if indice != idx_libro:

                similitud = self._similitud(
                    idx_libro,
                    indice
                )

                similitudes.append(
                    (
                        self.libros[indice].name,
                        similitud
                    )
                )

        similitudes.sort(
            key=lambda x: x[1],
            reverse=True
        )

        return similitudes[:num_libros]

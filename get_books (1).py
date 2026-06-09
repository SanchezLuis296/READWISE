import requests

from bs4 import BeautifulSoup

def get_links(n: int | list[int] = -1) -> tuple[ list[str], list[str] ]:
    """Obtiene los urls y los nombres de los libros del proyecto de Gutenberg
    deseados.

    Los libros se encuentran en formato txt bajo la sección descargados
    frecuentemente en:
        https://www.gutenberg.org/browse/scores/top.

    Los números `n` deben corresponder a los números en esta lista (empezando
    con uno).

    Parameters
    ----------
    n : int | list[int], optional
        Un entero o lista de enteros con los números de libros deseados.
        Escoge -1 (default) si se desean todos los libros.

    Returns
    -------
    links : list[str]
        Ligas a los archivos txt de los libros.
    titles : list[str]
        Títulos de los libros.
    """
    # Los libros top en el proyecto Gutenberg se encuentran aquí:
    url = "https://www.gutenberg.org/browse/scores/top"
    try:
        response = requests.get(url)

        # Parsear el contenido con BeautifulSoup
        parser = BeautifulSoup(response.text, 'html.parser')

        # Obten las ligas de los libros y sus nombres
        ### Introduzca su código ###
        libros = parser.find_all("ol")[0]

        elementos = libros.find_all("a")

        links = []
        titles = []

        for elemento in elementos:

            href = elemento.get("href")

            if href.startswith("/ebooks/"):

                book_id = href.split("/")[-1]

                txt_link = (
                    f"https://www.gutenberg.org/cache/epub/"
                    f"{book_id}/pg{book_id}.txt"
                )

                titulo = elemento.get_text()

                titulo = titulo.split("(")[0].strip()

                titulo = (
                    titulo
                    .replace("/", "-")
                    .replace(":", "")
                    .replace("?", "")
                    .replace('"', "")
                    + ".txt"
                )

                links.append(txt_link)

                titles.append(titulo)

        if n == -1:

            return links, titles

        if isinstance(n, int):

            n = [n]

        links_filtrados = []
        titulos_filtrados = []

        for indice in n:

            links_filtrados.append(
                links[indice - 1]
            )

            titulos_filtrados.append(
                titles[indice - 1]
            )

        return (
            links_filtrados,
            titulos_filtrados
        )

    except requests.exceptions.RequestException as e:
        print("wrong url for Gutenberg project")



def download_file(url, name, directory):
    """Guarda un archivo que se encuentra en un `url` bajo el nombre que demos
    en `name` en el directorio deseado.
    """
    response = requests.get(url, stream=True)
    name = directory + name
    with open(name, mode='wb') as file:
        for chunk in response.iter_content(chunk_size=10 * 1024):  #10kb chunks
            file.write(chunk)
    print(f"Downloaded file: {name}")

def store_files(links, names, directory='./'):
    """Guarda cada liga de la lista de ligas `links` en la computadora
    utilizando el directorio deseado y cada uno de los nombres en names.
    """
    for url, name in zip(links, names):
        download_file(url, name, directory)

def main(n = -1, directory='./'):
    links, titles = get_links(n)
    store_files(links, titles, directory)
    print("Done")

if __name__ == '__main__':
    directory = 'Books/'
    main(-1, directory)

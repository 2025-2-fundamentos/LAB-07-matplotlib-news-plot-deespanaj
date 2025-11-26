"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta.
"""

# pylint: disable=import-outside-toplevel


def pregunta_01():
    """
    Siga las instrucciones del video https://youtu.be/qVdwpxG_JpE para
    generar el archivo `files/plots/news.png`.

    Un ejemplo de la grafica final esta ubicado en la raíz de
    este repo.

    El gráfico debe salvarse al archivo `files/plots/news.png`.

    """
    import pandas as pd
    import matplotlib.pyplot as plt
    import os
    
    # Crear directorio de salida si no existe
    os.makedirs("files/plots", exist_ok=True)
    
    # Leer los datos (ajusta el nombre del archivo según corresponda)
    df = pd.read_csv("files/input/news.csv")
    
    # Crear la figura y el eje
    plt.figure(figsize=(12, 6))
    
    
    # Guardar la figura
    plt.savefig("files/plots/news.png", bbox_inches='tight', dpi=300)
    plt.close()


if __name__ == "__main__":
    pregunta_01()


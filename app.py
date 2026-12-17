"""Limpieza de raw_data.csv. Los estudiantes entregan este script.

Desde esta carpeta:

    uv sync
    uv run app.py
"""

# Rutas del sistema, para encontrar el CSV aunque lo lances desde otra carpeta.
from pathlib import Path

# pandas carga la tabla y la transforma.
import pandas as pd

# MinMaxScaler pasa columnas numéricas al rango 0-1.
from sklearn.preprocessing import MinMaxScaler

# Carpeta donde está este archivo.
BASE = Path(__file__).resolve().parent
# CSV sucio de entrada.
RAW = BASE / "raw_data.csv"
# CSV limpio de salida.
CLEAN = BASE / "clean_data.csv"


def quitar(df, mask, motivo):
    """Quita de la tabla las filas que cumplen la condición.

    mask marca esas filas. motivo es el texto que se imprime junto al conteo.
    Devuelve una copia de la tabla sin ellas.
    """
    # Cuenta cuántas filas cumplen la condición.
    n = int(mask.sum())
    # Muestra el motivo y ese conteo.
    print(f"{motivo}: {n}")
    # Devuelve la tabla sin esas filas.
    return df.loc[~mask].copy()


def main():
    """Limpia raw_data.csv y guarda clean_data.csv.

    Quita duplicados, arregla tipos, rellena huecos, descarta filas inválidas,
    recorta el descuento, crea el precio por unidad, codifica categoría y ciudad
    y escala las columnas numéricas a 0-1.
    """
    # Carga el CSV en una tabla.
    df = pd.read_csv(RAW)

    # Muestra cuántas filas llegaron.
    print("Filas al cargar:", df.shape[0])
    # Muestra el tipo de cada columna.
    print(df.dtypes)
    # Muestra cuántos vacíos hay en cada columna.
    print(df.isna().sum())

    # Guarda el número de filas antes de borrar duplicados.
    antes = len(df)
    # Elimina filas exactamente repetidas.
    df = df.drop_duplicates()
    # Muestra cuántas se fueron y cuántas quedan.
    print(f"Duplicados eliminados: {antes - len(df)}. Quedan {len(df)}")

    # Convierte el precio sin limpiar, solo para ver cuántos se perderían.
    ingenuo = pd.to_numeric(df["price"], errors="coerce").isna().sum()
    # Esos vacíos incluyen precios buenos que todavía llevan $ o una coma.
    print("Precios vacíos si se convierte sin limpiar:", int(ingenuo))

    df["price"] = (
        df["price"]
        # Pasa el precio a texto para poder editarlo.
        .astype(str)
        # Quita el símbolo de dólar.
        .str.replace("$", "", regex=False)
        # Quita la coma de los miles, como en 3,546.94.
        .str.replace(",", "", regex=False)
        # Quita espacios al inicio y al final.
        .str.strip()
        # Los textos que no son un precio pasan a vacío.
        .replace({"nan": pd.NA, "ND": pd.NA, "": pd.NA})
    )
    # Convierte el precio ya limpio a número. Lo ilegible queda vacío.
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    # Ahora solo cuentan los precios que de verdad faltaban.
    print("Precios vacíos después de limpiar:", int(df["price"].isna().sum()))

    # Cantidad a número. Lo ilegible queda vacío.
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    # Descuento a número. Lo ilegible queda vacío.
    df["discount"] = pd.to_numeric(df["discount"], errors="coerce")
    # Etiqueta a número. No se rellena: es la respuesta del modelo.
    df["returned"] = pd.to_numeric(df["returned"], errors="coerce")
    # Fecha a fecha real. no-fecha o 2024-13-40 quedan vacías.
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

    # Categoría sin espacios y con la misma mayúscula: " electronics " -> Electronics.
    df["category"] = df["category"].astype(str).str.strip().str.title()
    # Ciudad con el mismo criterio: " centro " -> Centro.
    df["city"] = df["city"].astype(str).str.strip().str.title()
    # Una categoría vacía vuelve a ser un hueco, no la palabra "Nan".
    df.loc[df["category"].isin(["", "Nan"]), "category"] = pd.NA
    # Una ciudad vacía vuelve a ser un hueco.
    df.loc[df["city"].isin(["", "Nan"]), "city"] = pd.NA

    # Muestra la mediana del precio, sin contar los vacíos.
    print("Mediana de price:", df["price"].median())
    # Muestra la mediana de la cantidad.
    print("Mediana de quantity:", df["quantity"].median())
    # Rellena el precio vacío con esa mediana.
    df["price"] = df["price"].fillna(df["price"].median())
    # Rellena la cantidad vacía con su mediana.
    df["quantity"] = df["quantity"].fillna(df["quantity"].median())
    # Un descuento vacío significa que no había descuento.
    df["discount"] = df["discount"].fillna(0)

    # Quita precios negativos o cero: no son una venta.
    df = quitar(df, df["price"] <= 0, "precio <= 0")
    # Quita cantidades negativas o cero: si no, luego se divide por cero.
    df = quitar(df, df["quantity"] <= 0, "cantidad <= 0")
    # Quita fechas ilegibles o vacías.
    df = quitar(df, df["order_date"].isna(), "fecha inválida o vacía")
    # Quita filas sin etiqueta: en supervisado no se inventa la respuesta.
    df = quitar(df, df["returned"].isna(), "sin etiqueta returned")
    # Muestra cuántas filas siguen en la tabla.
    print("Quedan", len(df))

    # Cuenta descuentos por debajo de 0 o por encima de 1.
    fuera = ((df["discount"] < 0) | (df["discount"] > 1)).sum()
    print("Descuentos fuera de rango:", int(fuera))
    # Los recorta al rango permitido: negativo a 0, mayor que 1 a 1.
    df["discount"] = df["discount"].clip(lower=0, upper=1)

    # La categoría que faltaba pasa a llamarse Desconocido.
    df["category"] = df["category"].fillna("Desconocido")
    # Columna nueva: cuánto cuesta cada unidad de ese pedido.
    df["price_per_quantity"] = df["price"] / df["quantity"]

    # El id del pedido y el del cliente no son características del modelo.
    df = df.drop(columns=["order_id", "customer_id"])
    # Cada categoría y cada ciudad pasan a una columna 0/1.
    df = pd.get_dummies(df, columns=["category", "city"])

    # Estas tres columnas numéricas se van a escalar.
    cols = ["price", "quantity", "price_per_quantity"]
    # El escalador aprende el mínimo y el máximo de cada una.
    scaler = MinMaxScaler()
    # Las reescribe entre 0 y 1.
    df[cols] = scaler.fit_transform(df[cols])

    # Guarda la tabla limpia. index=False no escribe el número de fila.
    df.to_csv(CLEAN, index=False)
    # El mínimo de las columnas escaladas tiene que ser 0.
    print(df[cols].min())
    # El máximo tiene que ser 1.
    print(df[cols].max())
    # Cuántas filas quedaron en el archivo.
    print("Filas guardadas:", len(df))
    # Ruta del archivo escrito.
    print("Archivo:", CLEAN)


# Ejecuta main solo cuando lanzas este archivo, no cuando otro script lo importa.
if __name__ == "__main__":
    main()

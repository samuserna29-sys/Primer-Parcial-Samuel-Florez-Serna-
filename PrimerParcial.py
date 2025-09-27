

#aquí estoy importando las librerías que me ayudan a trabajar con los datos y hacer los gráficos
import pandas as pd  #esta es para manejar tablas de datos
import numpy as np   #esta es para hacer cuentas con números
import matplotlib.pyplot as plt  #esta es para hacer los gráficos
from pandas.api.types import is_numeric_dtype, is_object_dtype  #esto me ayuda a saber si una columna es de texto o de números

#A Cargue los datos e identifique cuantas variables categóricas y numéricas hay 

#aquí leo el archivo que tiene los datos y lo guardo en una variable llamada df
df = pd.read_csv("archivo.csv", encoding='latin1')


#esto me muestra qué tipo de datos hay en cada columna (si es texto, número, etc)
print(df.dtypes)
#aquí veo las primeras filas de la tabla para saber cómo se ven los datos
print("Primeras filas del dataset:")
print(df.head())



#separo las columnas que son de texto y las que son de números
categoricas = [col for col in df.columns if is_object_dtype(df[col])]  #estas son las de texto
numericas = [col for col in df.columns if is_numeric_dtype(df[col])]   #estas son las de números
#imprimo cuántas columnas hay de cada tipo y sus nombres
print(f"Cantidad de variables categóricas: {len(categoricas)} -> {categoricas}")
print(f"Cantidad de variables numéricas: {len(numericas)} -> {numericas}")

#B Desarrolle un algoritmo que nos diga cuantas canciones de taylor swift hay en la base de datos 

#busco todas las canciones donde la artista es Taylor Swift
CancionesTaylor = df[df['artist(s)_name'].str.contains('Taylor Swift', case=False, na=False)]
#luego imprimo cuántas canciones de Taylor Swift hay
print(f"Número de canciones de Taylor Swift en el dataset: {len(CancionesTaylor)}")


#C encuentre la media de cada columna numérica en la base de datos(reporte la media de cada variable)
print("\nMedia de cada variable numérica:")
for col in numericas:
    media = df[col].mean()
    print(f"{col}: {media}")

#D Desarrolle una funcion que reciba como parametros su base de datos y un año de lanzamiento y le devuelva la lista de las canciones que salieron es año   


#esta función me da una lista de canciones que salieron antes de un año que yo le diga
def canciones_antes(df, anio):
    "Devuelve una lista de nombres de canciones lanzadas antes del año dado. "
    #aquí filtro la tabla para quedarme solo con las canciones de antes del año
    filtrado = df[df['released_year'] < anio]
    #luego devuelvo la lista de nombres de esas canciones
    return filtrado['track_name'].tolist()


#despues uso la función de arriba para dar un ejemplo de como puedo usar mi funcion "canciones_antes" dando un ejemplo con el año 2020
canciones_antes_2020 = canciones_antes(df, 2020)
print(f"Canciones lanzadas antes de 2020: {canciones_antes_2020}")

#E Cree una tabla con una funcion de agregacion, que cuente cuantas canciones de Taylor Swift y cuantas hay de Adele en la base de datos

#hago una tabla para ver cuántas canciones hay de Taylor Swift y de Adele
artistas = ['Taylor Swift', 'Adele']
conteo_canciones = {}
for artista in artistas:
    conteo = df[df['artist(s)_name'].str.contains(artista, case=False, na=False)].shape[0]
    conteo_canciones[artista] = conteo

#convierto el resultado en una tabla 
tabla_conteo = pd.DataFrame(list(conteo_canciones.items()), columns=['Artista', 'Cantidad de Canciones'])
print("\nTabla de cantidad de canciones por artista:")
print(tabla_conteo)


#F Desarrolle un subplot con dos graficos, el primero es un boxplot, relacione artist_count (eje x) con streams
#y el segundo un histograma con los años de lanzamiento

#aquí hago dos gráficos juntos: uno de cajas y uno de barras
plt.figure(figsize=(12, 5))

#a veces la columna de streams no es númeric, así que la convierto
df['streams'] = pd.to_numeric(df['streams'], errors='coerce')

#el primer gráfico es de cajas, pero ahora lo hago con matplotlib puro para que no se duplique
plt.subplot(1, 2, 1)
plt.title('Boxplot: Streams vs Artist Count')
plt.xlabel('artist_count')
plt.ylabel('streams')
#agrupo los datos por artist_count y hago una lista de streams para cada grupo
data_box = [df[df['artist_count'] == val]['streams'].dropna() for val in sorted(df['artist_count'].unique())]
plt.boxplot(data_box, labels=sorted(df['artist_count'].unique()))

#el segundo gráfico es un histograma de los años en que salieron las canciones
plt.subplot(1, 2, 2)
plt.title('Histograma de años de lanzamiento')
plt.xlabel('released_year')
plt.ylabel('Cantidad de canciones')
plt.hist(df['released_year'].dropna(), bins=20, color='skyblue', edgecolor='black')

plt.tight_layout()
plt.show()
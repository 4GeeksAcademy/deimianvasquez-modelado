Aprendizaje Supervisado: Predicción con Datos Etiquetados



00.0 Bienvenido a los Modelos de Predicción
Imagina que cada vez que abres Netflix, te sugiere una película que podrías amar, o cuando tu banco te alerta sobre una transacción sospechosa, es un modelo de predicción trabajando silenciosamente detrás de escena. Estos modelos no son magia; son funciones matemáticas que han aprendido patrones a partir de datos para hacer predicciones inteligentes.

¿Qué Son los Modelos de Predicción?
GENERANDO: Ilustración conceptual de un modelo de predicción como una función que mapea características de entrada a predicciones de salida, representado por un flujo desde puntos de datos (como preferencias de usuario, detalles de transacciones) hacia una caja de modelo entrenado, que luego produce predicciones como películas recomendadas o alertas de fraude. La ilustración usa formas simples y flechas para clarificar el flujo de información y el proceso de aprendizaje.

Un modelo de predicción es una función que toma datos de entrada (llamados características) y produce una salida (llamada predicción). Por ejemplo, Netflix analiza tu historial de visualización y calificaciones (características) para predecir qué programas podrías disfrutar (predicción).

Estos modelos aprenden de ejemplos en lugar de seguir reglas codificadas rígidamente. Piénsalo como un estudiante que estudia exámenes pasados y mejora sus respuestas con el tiempo. Este proceso de aprendizaje se llama entrenamiento.

¿Por Qué Deberías Importarte?
Los modelos de predicción impulsan muchas tecnologías que usas a diario:

Netflix recomienda programas basados en tus preferencias.
Visa detecta transacciones fraudulentas en milisegundos.
Spotify predice qué usuarios podrían dejar de usar el servicio.
Airbnb pronostica precios óptimos para los anuncios.
Entender cómo funcionan estos modelos te da una ventana al futuro de la tecnología inteligente.

¿Qué Aprenderás?
Al final de este curso, serás capaz de:

Explicar qué es un modelo y cómo aprende.
Describir paso a paso el ciclo de vida del aprendizaje supervisado.
Identificar aplicaciones reales de modelos de predicción.
Distinguir entre modelos de clasificación y regresión.
Aún no se requiere programación — este curso construye una base conceptual sólida para prepararte para habilidades prácticas futuras.

01.0 ¿Qué es un Modelo?
Imagina que quieres construir un sistema que pueda decir si un correo electrónico es spam o no. Podrías escribir reglas explícitas como "si el correo contiene la palabra 'gratis', márcalo como spam." Pero este enfoque se vuelve rápidamente complicado y frágil porque los correos spam cambian constantemente.

En cambio, un modelo aprende a partir de ejemplos. Observa miles de correos etiquetados como "spam" o "no spam" y descubre patrones que los distinguen. Este sistema aprendido es una función matemática que toma datos de entrada (llamados características) y produce una salida (llamada predicción).

GENERANDO: Ilustración conceptual de un modelo de predicción como una función que mapea características de entrada a predicciones de salida, representado por un flujo desde puntos de datos (como preferencias de usuario, detalles de transacciones) hacia una caja de modelo entrenado, que luego genera predicciones como películas recomendadas o alertas de fraude. La ilustración usa formas simples y flechas para aclarar el flujo de información y el proceso de aprendizaje.

Este diagrama muestra:

Características de entrada: Puntos de datos que describen el ejemplo (por ejemplo, contenido del correo, historial del usuario).
Modelo entrenado: La función aprendida que procesa las características.
Salida de predicción: La decisión o estimación del modelo (por ejemplo, spam/no spam, estimación de precio).
Modelos vs Código Tradicional
Código tradicional: Reglas explícitas escritas por programadores (por ejemplo, sentencias if/else).
Modelo: Una función aprendida a partir de datos que mapea características a predicciones.
Piensa en un filtro de spam:

Tradicional: Reglas codificadas como "si el asunto contiene 'gana', márcalo como spam."
Modelo: Aprende de miles de correos etiquetados qué características suelen indicar spam.
¿Qué significa entrenar?
Entrenar es el proceso de ajustar los parámetros internos del modelo para que sus predicciones coincidan con las respuestas correctas en los datos de entrenamiento.

El modelo comienza con parámetros aleatorios.
Hace predicciones sobre los ejemplos de entrenamiento.
Compara las predicciones con las etiquetas reales.
Ajusta los parámetros para reducir errores.
Esto es como un estudiante que estudia exámenes anteriores y mejora sus respuestas basándose en la retroalimentación.

¿Qué significa predecir?
Una vez entrenado, el modelo puede hacer predicciones sobre nuevos datos que nunca ha visto antes.

El modelo aplica la función aprendida a nuevas entradas.
Genera predicciones basadas en los patrones que aprendió.
Importante: Los nuevos datos deben ser similares en tipo y dominio a los datos de entrenamiento para que el modelo generalice bien.

Por ejemplo, un modelo entrenado con precios de casas en España no predecirá bien para apartamentos en Buenos Aires sin reentrenamiento.

Entender un modelo como una función aprendida te ayuda a ver cómo los sistemas basados en datos se adaptan y mejoran con el tiempo, yendo más allá de reglas rígidas hacia predicciones flexibles e inteligentes.


01.1 Cómo Funciona el Aprendizaje Supervisado
El aprendizaje supervisado no se trata solo de algoritmos — es un proceso que guía cómo construimos modelos de predicción paso a paso. Entender este proceso te ayuda a aplicar el aprendizaje automático a cualquier problema, sin importar el algoritmo.

Exploremos el ciclo de vida del aprendizaje supervisado en 8 pasos usando un ejemplo práctico: predecir precios de casas basándonos en características como tamaño, ubicación y número de habitaciones.

1. Definir el Problema
¿Qué estamos tratando de predecir? Aquí, el objetivo es estimar el precio de una casa dadas sus características. La variable objetivo es el precio de la casa, que es un número continuo.

2. Obtener Datos
Recopilamos un conjunto de datos de ventas de casas pasadas. Cada ejemplo (u observación) es una venta de casa, con información sobre sus características y el precio real de venta (la etiqueta).

3. Preparar los Datos
Antes de entrenar, limpiamos los datos:

Rellenar valores faltantes
Normalizar características numéricas (por ejemplo, tamaño)
Codificar características categóricas (por ejemplo, vecindario)
Esto asegura que el modelo pueda procesar las entradas de manera efectiva.

4. Elegir un Modelo
Dado que el precio es un número continuo, seleccionamos un tipo de modelo de regresión, como regresión lineal o árboles de decisión.

5. Entrenar
El modelo aprende ajustando sus parámetros internos para minimizar la diferencia entre los precios predichos y los precios reales en los datos de entrenamiento.

6. Evaluar
Probamos el modelo en un conjunto de validación separado que no ha visto antes para medir la precisión. Métricas como el Error Cuadrático Medio (MSE) ayudan a cuantificar el rendimiento.

7. Predecir
Una vez entrenado y evaluado, el modelo predice precios para nuevas casas usando sus características.

8. Mejorar
Podemos mejorar el modelo añadiendo más datos, refinando características o probando diferentes algoritmos.

Vocabulario Clave con un Conjunto de Datos de Ejemplo
Observación (Casa)	Tamaño (pies²)	Habitaciones	Ubicación	Precio (Etiqueta)
1	1500	3	Centro	$350,000
2	2000	4	Suburbios	$420,000
3	1200	2	Centro	$300,000
Conjunto de Datos: La tabla completa de ventas de casas (todas las observaciones).
Características: Entradas como Tamaño, Habitaciones, Ubicación.
Variable Objetivo: La salida que queremos predecir — Precio.
Etiquetas: Los precios reales en el conjunto de datos.
Observaciones: Cada fila que representa una venta de casa.
Entender este ciclo de vida y vocabulario te da una base sólida para abordar cualquier problema de aprendizaje supervisado.

01.2 Para Qué Se Usan Los Modelos
Los modelos de predicción están en todas partes, impulsando silenciosamente las aplicaciones y servicios que usas a diario. Exploremos cinco ejemplos del mundo real para ver cómo estos modelos toman características de entrada estructuradas y producen predicciones significativas.

1. Motor de Recomendación de Netflix
Netflix predice qué programas o películas podrías disfrutar basándose en tu comportamiento pasado y las preferencias de usuarios similares.

Características: Historial de visualización del usuario, calificaciones dadas, tiempo de visualización y patrones de usuarios similares.
Salida: Una lista clasificada de títulos que se predice serán calificados con 4 estrellas o más.
GENERATING: Ilustración conceptual que muestra datos del usuario como historial de visualización y calificaciones fluyendo hacia un modelo representado por un embudo, que produce una lista clasificada de títulos recomendados, codificados por colores para diferenciar características de entrada y recomendaciones de salida

Este modelo ayuda a Netflix a personalizar tu experiencia aprendiendo de tus interacciones y las de otros.

2. Detección de Fraude de Visa
Visa evalúa cada transacción en menos de 100 milisegundos para detectar posibles fraudes.

Características: Categoría del comerciante, monto de la transacción, hora del día, país y velocidad reciente de transacciones.
Salida: Una puntuación de probabilidad de fraude que activa bloqueos en transacciones sospechosas.
GENERATING: Ilustración conceptual que representa un vector de características de transacción entrando a un modelo, que produce una puntuación de probabilidad de fraude, con flechas que muestran el flujo y etiquetas para cada característica como monto y hora

Esta evaluación rápida ayuda a proteger tu dinero señalando actividad inusual al instante.

3. Asistencia Médica de Diagnóstico Aidoc
Aidoc utiliza IA para ayudar a radiólogos resaltando áreas en tomografías computarizadas que pueden indicar embolia pulmonar.

Características: Patrones visuales aprendidos de miles de tomografías computarizadas etiquetadas.
Salida: Un mapa de probabilidad que resalta regiones con alta probabilidad de contener embolias.
Ejemplo Interactivo de Mapa de Calor
Imagina una imagen de tomografía computarizada con un mapa de calor superpuesto que muestra áreas con mayores probabilidades en colores cálidos. Esta ayuda visual permite a los médicos enfocarse rápidamente en regiones críticas.

La imagen no está disponible temporalmente.


Esta aplicación demuestra cómo los modelos pueden interpretar imágenes médicas complejas para apoyar el diagnóstico.

4. Predicción de Cancelación en Spotify
Spotify predice qué usuarios podrían cancelar su suscripción pronto para interactuar con ellos proactivamente.

Características: Días desde la última sesión, saltos por sesión, tasa de creación de listas de reproducción.
Salida: Puntuación de probabilidad de cancelación usada para activar campañas de retención.
Característica	Valor de Ejemplo
Días desde última sesión	15
Saltos por sesión	3
Tasa de creación de listas	0.2 por día
El modelo usa estas métricas de compromiso para estimar la probabilidad de que un usuario se vaya.

5. Pronóstico de Precios en Airbnb
Airbnb predice el precio óptimo por noche para los alojamientos para maximizar los ingresos de los anfitriones.

Características: Ubicación, comodidades, demanda estacional, eventos cercanos, tasas históricas de reservas.
Salida: Precio recomendado por noche.
Característica	Valor de Ejemplo
Ubicación	Centro de la ciudad
Comodidades	WiFi, Cocina, Estacionamiento
Demanda estacional	Alta (verano)
Eventos cercanos	Festival de música
Reservas históricas	80% de ocupación
Precio Predicho: $150 por noche

Este modelo ayuda a los anfitriones a establecer precios competitivos basados en múltiples factores.

Insight Clave
En todos estos ejemplos, el patrón es consistente: características de entrada estructuradas alimentan una función entrenada que produce una salida única escalar o categórica. Aunque los dominios difieren, la estructura subyacente de los modelos de predicción permanece igual.

Entender este patrón es esencial para aplicar el aprendizaje supervisado de manera efectiva en cualquier contexto.

01.3 Clasificación vs Regresión
Entender si tu tarea de predicción es un problema de clasificación o de regresión es crucial para seleccionar el modelo y enfoque adecuados.

La Regla Simple de Decisión
Si tu objetivo de predicción es una categoría o etiqueta, usa clasificación.
Si tu objetivo de predicción es un número continuo, usa regresión.
Ejemplos del Mundo Real
Detección de Fraude con Tarjetas Visa: Predice si una transacción es fraudulenta o no. Este es un problema de clasificación binaria con dos clases: fraude o no fraude.
Pronóstico de Precios en Airbnb: Predice el precio óptimo por noche, un valor continuo, por lo que es un problema de regresión.
Tabla Comparativa: Clasificación vs Regresión
Aspecto	Clasificación	Regresión
Tipo de Salida	Categorías discretas (etiquetas)	Valores numéricos continuos
Pregunta Ejemplo	"¿A qué categoría pertenece este correo?"	"¿Qué precio deberíamos fijar para este anuncio?"
Salida Ejemplo	Spam / No Spam	$120 por noche
Algoritmo Ejemplo	Regresión Logística (binaria)	Regresión Lineal
Aplicando la Regla
Al preparar tu conjunto de datos, asegúrate de que tu variable objetivo coincida con el tipo de problema:

Usa etiquetas categóricas para clasificación.
Usa valores numéricos para regresión.
Considera el ejemplo de predecir la pérdida de usuarios:

Si quieres una bandera de sí/no, trátalo como un problema de clasificación.
Si quieres una puntuación de probabilidad para cada resultado, usa un clasificador probabilístico — la salida sigue siendo un modelo de clasificación, uno que proporciona probabilidades calibradas en lugar de una etiqueta fija.
Ambos enfoques son válidos pero requieren técnicas de modelado diferentes.

Dominar esta regla de decisión agiliza la selección y evaluación de tu modelo, estableciendo una base sólida para implementar aprendizaje supervisado de manera efectiva.

03.0 Qué Sigue
Ahora tienes una base conceptual sólida en aprendizaje supervisado: entiendes qué es un modelo, cómo funciona el ciclo de vida del aprendizaje supervisado paso a paso, cómo son las aplicaciones en el mundo real y cómo distinguir la clasificación de la regresión.

GENERANDO: Ilustración conceptual del aprendizaje supervisado que muestra características de entrada fluyendo hacia un modelo entrenado, que produce predicciones. La imagen usa cuadros codificados por colores que representan datos, modelo y predicciones, con flechas que indican el flujo desde los datos en bruto a través del modelo hasta obtener conocimientos accionables. Las anotaciones explican cada paso claramente, enfatizando la transformación de datos a predicción.

¿Qué Sigue?
Ahora que tienes una base conceptual sólida, las próximas lecciones se adentrarán en el lado práctico:

Preparación de Datos: Aprende cómo limpiar, normalizar y estructurar datos para que los modelos puedan aprender eficazmente.

Algoritmos de Clasificación: Explora árboles de decisión y métodos de conjunto con código real en Python usando scikit-learn.

Algoritmos de Regresión: Descubre regresión lineal, XGBoost, Random Forest y cómo evaluar el rendimiento del modelo.

Tu comprensión de estos conceptos hará que las próximas lecciones de codificación sean mucho más claras y significativas.

00.0 Bienvenido a la Preparación de Datos
La preparación de datos es el puente esencial entre los datos en bruto y los modelos de aprendizaje automático efectivos. Los datos en bruto, tal como se recopilan de diversas fuentes, suelen ser desordenados, inconsistentes e incompletos. Alimentar un modelo directamente con estos datos puede conducir a resultados poco fiables o engañosos.

¿Por qué no se pueden usar los datos en bruto directamente?
Inconsistencias: Los datos pueden contener errores como valores negativos donde solo tienen sentido los positivos (por ejemplo, metros cuadrados negativos).
Valores faltantes: Campos importantes pueden estar ausentes o nulos, lo que hace que los modelos aprendan de información incompleta.
Duplicados: Registros repetidos pueden sesgar el modelo.
Estos problemas resaltan la necesidad de un proceso cuidadoso de preparación para garantizar la calidad de los datos.

La tubería ETL: Extraer, Transformar, Cargar
El proceso de preparación de datos para el aprendizaje automático se estructura comúnmente como una tubería ETL:

Extraer: Recopilar datos en bruto de fuentes como bases de datos, APIs o archivos.
Transformar: Limpiar, validar, normalizar, enriquecer y aplicar reglas de negocio para hacer que los datos sean consistentes y útiles.
Cargar: Almacenar los datos transformados en un sistema listo para el entrenamiento del modelo.
La etapa de Transformar es el corazón de este proceso, donde reside la mayor parte del esfuerzo e impacto.

Preparando el camino para tu aprendizaje
A lo largo de este curso, aprenderás a:

Identificar y corregir problemas comunes de datos.
Aplicar técnicas de transformación para preparar datos.
Construir una tubería de transformación usando Python.
Entender dónde y cómo almacenar datos limpios para el aprendizaje automático.
Dominar estas habilidades asegura que tus modelos aprendan de datos precisos y significativos, mejorando su rendimiento y fiabilidad.

01.0 Comprendiendo ETL y Transformación
La preparación de datos es la columna vertebral del aprendizaje automático exitoso. Ahora que conoces la estructura general del pipeline ETL, profundicemos en cada etapa, enfocándonos especialmente en la etapa de Transformación — el corazón para convertir datos en bruto en entradas listas para el modelo.

¿Qué es ETL?
ETL significa Extraer, Transformar, Cargar:

Extraer: Recolectar datos en bruto de diversas fuentes como bases de datos, APIs o archivos.
Transformar: Limpiar, validar, normalizar, enriquecer, eliminar duplicados y aplicar reglas de negocio para hacer que los datos sean consistentes y útiles.
Cargar: Almacenar los datos transformados en un sistema listo para el entrenamiento del modelo.
Aunque la extracción y la carga son importantes, la etapa de Transformación requiere el mayor esfuerzo y tiene el mayor impacto en la calidad del modelo.

¿Por qué es central la etapa de Transformación?
Los datos en bruto suelen ser desordenados e inconsistentes. La etapa de Transformación:

Corrige errores e inconsistencias.
Asegura que los datos sigan formatos y reglas esperadas.
Escala y codifica los datos para el consumo del modelo.
Añade características significativas para mejorar el rendimiento del modelo.
Sin una transformación adecuada, los modelos aprenden del ruido y los errores, lo que conduce a predicciones pobres.

Las seis operaciones de transformación
Exploremos las seis operaciones clave que moldean tus datos durante la transformación:

Limpieza
Corregir datos rotos: manejar valores faltantes, corregir errores de tipo y estandarizar formatos.
Validación
Establecer filtros de calidad: rechazar o marcar datos que violen el esquema o las reglas de negocio.
Normalización
Reescalar características numéricas a rangos comunes (por ejemplo, de 0 a 1) para ayudar a los modelos a aprender eficazmente.
Enriquecimiento
Añadir nuevas características derivadas de datos existentes para proporcionar mejores señales.
Eliminación de duplicados
Eliminar registros duplicados que pueden sesgar el entrenamiento del modelo.
Reglas de negocio
Aplicar restricciones específicas del dominio para asegurar que los datos se alineen con la lógica del mundo real.
Visualizando el pipeline ETL y las operaciones de transformación
Operaciones de Transformación

Extraer: Recolectar Datos en Bruto

Transformar: Preparar Datos

Cargar: Almacenar Datos Limpios

Limpieza

Validación

Normalización

Enriquecimiento

Eliminación de Duplicados

Reglas de Negocio

Este diagrama muestra cómo los datos fluyen a través del pipeline ETL, con la etapa de Transformación desglosada en sus operaciones clave. Cada paso se construye sobre el anterior para asegurar la calidad y utilidad de los datos.

Ejemplo del mundo real
Imagina un conjunto de datos de ventas de productos:

Limpieza: Corregir precios registrados como "N/A" o faltantes.
Validación: Eliminar filas donde el precio sea negativo.
Eliminación de duplicados: Eliminar registros de ventas repetidos.
Normalización: Escalar precios y cantidades a un rango de 0 a 1.
Enriquecimiento: Añadir una característica como "días_desde_última_compra."
Reglas de negocio: Limitar las tasas de descuento entre 0 y 1.
Al aplicar estos pasos, los datos se vuelven confiables y están listos para entrenar modelos que predigan tendencias de ventas.

Resumen
Comprender ETL y especialmente la etapa de Transformación te prepara para manejar desafíos de datos del mundo real. Dominar estas seis operaciones de transformación es esencial para construir pipelines robustos de aprendizaje automático.

A continuación, exploraremos en detalle las dos primeras operaciones: Limpieza y Validación.

01.1 Técnicas de Limpieza y Validación
La limpieza y validación de datos son pasos esenciales para transformar datos en bruto en un conjunto de datos confiable listo para el aprendizaje automático. En esta lección, exploraremos cómo manejar problemas comunes de datos como duplicados, valores faltantes, errores de tipo y registros inválidos, asegurando que tus datos sean consistentes y confiables.

Eliminación de Duplicados
Los registros duplicados pueden sesgar tu modelo al sobre-representar ciertos puntos de datos. Es importante identificar y eliminar duplicados exactos temprano en tu flujo de trabajo.

python
import pandas as pd

df = pd.read_csv('ecommerce_data.csv')

# Eliminar filas duplicadas exactas
original_count = len(df)
df = df.drop_duplicates()
print(f"Se eliminaron {original_count - len(df)} filas duplicadas")
Manejo de Valores Faltantes
Los datos faltantes son comunes y deben ser tratados con cuidado. Para columnas numéricas como price y quantity, rellenar los valores faltantes con la mediana suele ser una opción robusta que evita sesgar los datos.

python
median_price = df['price'].median()
df['price'] = df['price'].fillna(median_price)

median_quantity = df['quantity'].median()
df['quantity'] = df['quantity'].fillna(median_quantity)
Nota: Evita rellenar valores faltantes con cero a menos que cero sea un valor predeterminado significativo en tu contexto.

Corrección de Errores de Tipo
Las inconsistencias en los tipos de datos pueden causar errores posteriores. Por ejemplo, las fechas almacenadas como cadenas deben convertirse a objetos datetime. Usa coerción para manejar formatos inválidos de manera elegante.

python
df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
Las filas con fechas inválidas tendrán NaT (Not a Time), que puedes detectar y manejar durante la validación.

Validación: Aplicando Esquemas y Reglas de Negocio
La validación asegura que tus datos cumplan con estándares de calidad rechazando o marcando registros inválidos.

Validación de Precio: Elimina filas donde el precio sea cero o negativo, ya que son inválidas para datos de ventas.
python
invalid_price_rows = df[df['price'] <= 0]
print(f"Eliminando {len(invalid_price_rows)} filas con precios inválidos")
df = df[df['price'] > 0]
Validación de Fecha: Elimina filas con fechas de pedido faltantes o inválidas.
python
invalid_dates = df[df['order_date'].isna()]
print(f"Eliminando {len(invalid_dates)} filas con fechas de pedido inválidas")
df = df.dropna(subset=['order_date'])
Mejores Prácticas
Registra todas las eliminaciones de datos: Siempre lleva un registro de cuántas filas se eliminan y por qué para mantener la transparencia.
Distingue limpieza de validación: La limpieza corrige datos rotos; la validación establece filtros de calidad para rechazar datos que no pueden ser corregidos.
Escribe reglas de validación legibles: Expresa las reglas de negocio en código que personas no técnicas puedan entender.
Resumen
Al aplicar estas técnicas de limpieza y validación, aseguras que tu conjunto de datos sea consistente, preciso y esté listo para pasos posteriores de transformación como normalización y enriquecimiento.

Propuesta de Desafío Práctico

01.2 Métodos de Normalización y Enriquecimiento
Los datos que han sido limpiados y validados están listos para los siguientes pasos cruciales: normalización, codificación, enriquecimiento y aplicación de reglas de negocio. Estas transformaciones ayudan a que tu modelo de aprendizaje automático entienda mejor los datos al ponerlos en un formato consistente y significativo.

1. Normalización: Escalado de Características Numéricas
Los datos numéricos en bruto a menudo vienen en diferentes rangos, lo que puede confundir a muchos algoritmos de aprendizaje automático. Por ejemplo, una columna "precio" puede variar de 1 a 10,000, mientras que "cantidad" varía de 1 a 100. La normalización reescala estas características a una escala común.

Técnicas Comunes
Escalado Min-Max: Reescala los valores a un rango fijo, usualmente [0, 1].

python
from sklearn.preprocessing import MinMaxScaler

scaler = MinMaxScaler()
df[['price', 'quantity']] = scaler.fit_transform(df[['price', 'quantity']])
Estandarización Z-Score: Reescala los datos para que tengan media 0 y desviación estándar 1.

python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
df[['price', 'quantity']] = scaler.fit_transform(df[['price', 'quantity']])
Cuándo Usar Cada Uno
Usa Escalado Min-Max cuando quieras preservar la forma de la distribución original y mantener los valores acotados.
Usa Estandarización Z-Score cuando tus datos estén distribuidos normalmente o cuando quieras centrar los datos.
Consejo: Siempre ajusta el escalador solo con tus datos de entrenamiento para evitar filtración de datos.

2. Codificación de Variables Categóricas
Los modelos de aprendizaje automático requieren entrada numérica, por lo que las variables categóricas como "categoría" deben ser convertidas.

Codificación One-Hot
Transforma cada categoría en una nueva columna binaria que indica presencia (1) o ausencia (0).

python
# Ejemplo: columna 'category' con valores 'red', 'green', 'blue'
df = pd.get_dummies(df, columns=['category'])
Esto crea columnas como category_red, category_green y category_blue.

Advertencia: Evita codificar one-hot columnas con cardinalidad muy alta (muchos valores únicos) ya que crea muchas columnas dispersas.

3. Enriquecimiento del Conjunto de Datos con Características Derivadas
Agregar nuevas características derivadas de datos existentes puede mejorar el rendimiento del modelo al proporcionar señales adicionales.

Ejemplo: Días Desde el Registro
python
import pandas as pd

df['signup_date'] = pd.to_datetime(df['signup_date'])
df['days_since_signup'] = (pd.Timestamp.today() - df['signup_date']).dt.days
Esta nueva característica captura cuánto tiempo lleva un usuario registrado, lo que podría correlacionar con su comportamiento.

Otras Ideas de Enriquecimiento
Características agregadas como el valor promedio de compra por usuario.
Ratios como price_per_quantity = price / quantity (maneja cuidadosamente la división por cero).
4. Aplicación de Reglas de Negocio
Las reglas de negocio imponen restricciones específicas del dominio para mantener los datos significativos.

Ejemplo: Limitar Tasas de Descuento
python
df['discount'] = df['discount'].clip(lower=0, upper=1)
Esto asegura que los valores de descuento se mantengan entre 0 y 1, evitando que datos inválidos distorsionen el modelo.

Por Qué Importan las Reglas de Negocio
Previenen valores atípicos o inválidos que podrían engañar al modelo, como descuentos negativos o precios poco realistas.

Oportunidad de Práctica
Intenta agregar una nueva característica derivada a tu conjunto de datos, como price_per_quantity = price / quantity. Recuerda manejar los casos donde quantity pueda ser cero o esté ausente para evitar errores.

Resumen
Normalización reescala características numéricas para rangos consistentes.
Codificación convierte datos categóricos en forma numérica.
Enriquecimiento añade nuevas características significativas derivadas de datos existentes.
Reglas de negocio imponen restricciones del dominio para mantener la calidad de los datos.
Estos pasos preparan tus datos para que sean más informativos y amigables para el modelo.

01.2 Métodos de Normalización y Enriquecimiento
Los datos que han sido limpiados y validados están listos para los siguientes pasos cruciales: normalización, codificación, enriquecimiento y aplicación de reglas de negocio. Estas transformaciones ayudan a que tu modelo de aprendizaje automático entienda mejor los datos al ponerlos en un formato consistente y significativo.

1. Normalización: Escalado de Características Numéricas
Los datos numéricos en bruto a menudo vienen en diferentes rangos, lo que puede confundir a muchos algoritmos de aprendizaje automático. Por ejemplo, una columna "precio" puede variar de 1 a 10,000, mientras que "cantidad" varía de 1 a 100. La normalización reescala estas características a una escala común.

Técnicas Comunes
Escalado Min-Max: Reescala los valores a un rango fijo, usualmente [0, 1].

python
from sklearn.preprocessing import MinMaxScaler

scaler = MinMaxScaler()
df[['price', 'quantity']] = scaler.fit_transform(df[['price', 'quantity']])
Estandarización Z-Score: Reescala los datos para que tengan media 0 y desviación estándar 1.

python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
df[['price', 'quantity']] = scaler.fit_transform(df[['price', 'quantity']])
Cuándo Usar Cada Uno
Usa Escalado Min-Max cuando quieras preservar la forma de la distribución original y mantener los valores acotados.
Usa Estandarización Z-Score cuando tus datos estén distribuidos normalmente o cuando quieras centrar los datos.
Consejo: Siempre ajusta el escalador solo con tus datos de entrenamiento para evitar filtración de datos.

2. Codificación de Variables Categóricas
Los modelos de aprendizaje automático requieren entrada numérica, por lo que las variables categóricas como "categoría" deben ser convertidas.

Codificación One-Hot
Transforma cada categoría en una nueva columna binaria que indica presencia (1) o ausencia (0).

python
# Ejemplo: columna 'category' con valores 'red', 'green', 'blue'
df = pd.get_dummies(df, columns=['category'])
Esto crea columnas como category_red, category_green y category_blue.

Advertencia: Evita codificar one-hot columnas con cardinalidad muy alta (muchos valores únicos) ya que crea muchas columnas dispersas.

3. Enriquecimiento del Conjunto de Datos con Características Derivadas
Agregar nuevas características derivadas de datos existentes puede mejorar el rendimiento del modelo al proporcionar señales adicionales.

Ejemplo: Días Desde el Registro
python
import pandas as pd

df['signup_date'] = pd.to_datetime(df['signup_date'])
df['days_since_signup'] = (pd.Timestamp.today() - df['signup_date']).dt.days
Esta nueva característica captura cuánto tiempo lleva un usuario registrado, lo que podría correlacionar con su comportamiento.

Otras Ideas de Enriquecimiento
Características agregadas como el valor promedio de compra por usuario.
Ratios como price_per_quantity = price / quantity (maneja cuidadosamente la división por cero).
4. Aplicación de Reglas de Negocio
Las reglas de negocio imponen restricciones específicas del dominio para mantener los datos significativos.

Ejemplo: Limitar Tasas de Descuento
python
df['discount'] = df['discount'].clip(lower=0, upper=1)
Esto asegura que los valores de descuento se mantengan entre 0 y 1, evitando que datos inválidos distorsionen el modelo.

Por Qué Importan las Reglas de Negocio
Previenen valores atípicos o inválidos que podrían engañar al modelo, como descuentos negativos o precios poco realistas.

Oportunidad de Práctica
Intenta agregar una nueva característica derivada a tu conjunto de datos, como price_per_quantity = price / quantity. Recuerda manejar los casos donde quantity pueda ser cero o esté ausente para evitar errores.

Resumen
Normalización reescala características numéricas para rangos consistentes.
Codificación convierte datos categóricos en forma numérica.
Enriquecimiento añade nuevas características significativas derivadas de datos existentes.
Reglas de negocio imponen restricciones del dominio para mantener la calidad de los datos.
Estos pasos preparan tus datos para que sean más informativos y amigables para el modelo.

01.3 Desafío de Transformación de un Conjunto de Datos
En esta lección, pondrás en práctica los pasos esenciales de transformación de datos necesarios para preparar datos en bruto para modelos de aprendizaje automático. Trabajarás con un archivo CSV en bruto y aplicarás una tubería completa de transformación usando Python y Pandas.

Lo que Harás
Cargar el conjunto de datos en bruto desde un archivo CSV.
Eliminar filas duplicadas para evitar sesgos en tu modelo.
Manejar valores numéricos faltantes rellenándolos con la mediana de sus respectivas columnas.
Normalizar las columnas numéricas (price y quantity) a un rango [0, 1] usando escalado Min-Max.
Guardar el conjunto de datos limpio y normalizado en un nuevo archivo CSV.
Por Qué Estos Pasos Son Importantes
Eliminar duplicados asegura que tu modelo no se sobreajuste a datos repetidos.
Rellenar valores faltantes con la mediana preserva mejor la distribución que usar la media o rellenar con cero.
La normalización ayuda a que los modelos converjan más rápido y funcionen mejor al poner las características en la misma escala.
Guardar los datos limpios los prepara para las siguientes etapas en tu tubería de aprendizaje automático.
Fragmento de Código de Ejemplo
python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

# Cargar datos en bruto
 df = pd.read_csv('raw_data.csv')

# Eliminar duplicados
 df = df.drop_duplicates()

# Rellenar valores faltantes con la mediana
 for col in ['price', 'quantity']:
     df[col] = df[col].fillna(df[col].median())

# Normalizar columnas numéricas
 scaler = MinMaxScaler()
 df[['price', 'quantity']] = scaler.fit_transform(df[['price', 'quantity']])

# Guardar datos limpios
 df.to_csv('clean_data.csv', index=False)

print(f'Hecho. {len(df)} filas guardadas en clean_data.csv')
Tu Desafío
Completa la tubería de transformación llenando las partes faltantes del código. Asegúrate de:

Eliminar filas duplicadas.
Rellenar valores faltantes en price y quantity con la mediana.
Normalizar estas columnas al rango [0, 1].
Guardar el conjunto de datos limpio en clean_data.csv.
Intenta extender la tubería manejando datos categóricos faltantes o normalizando columnas numéricas adicionales si quieres un desafío extra.

02.0 Introducción a la Carga de Datos
Cuando piensas en la canalización ETL, la etapa de Carga podría parecer simplemente guardar datos en disco. Pero en realidad, la carga es un paso crucial que decide dónde vive tu dato transformado y cómo puede ser utilizado. Esta elección moldea todo el flujo de trabajo de aprendizaje automático que sigue.

¿Qué es la Carga en ETL?
Cargar significa persistir tus datos limpios y transformados en un sistema de almacenamiento diseñado para propósitos específicos. A diferencia de la transformación, que remodela los datos en memoria, la carga hace que los datos sean duraderos y accesibles para uso futuro.

Imagina tus datos como una comida preparada en una cocina (la etapa de transformación). La carga es como decidir si servirla en un plato, empacarla en una lonchera o guardarla en el refrigerador. Cada opción se adapta a diferentes necesidades y usuarios.

¿Por qué la Carga es una Etapa Separada?
Temporal vs. Permanente: La transformación ocurre en memoria o almacenamiento temporal. La carga guarda los datos permanentemente.
Acceso y Rendimiento: Dónde se cargan los datos afecta quién puede acceder a ellos, qué tan rápido y a qué costo.
Alineación de Propósitos: Diferentes tareas y equipos de ML necesitan datos en distintos formatos y ubicaciones.
Vista Previa de Destinos de Datos
Hay cuatro tipos principales de destinos de datos donde puedes cargar tus datos transformados:

Lago de Datos

Almacena datos en bruto y semi-procesados en cualquier formato (CSV, JSON, imágenes).
Usado por ingenieros de datos y trabajos batch de ML.
Soporta almacenamiento a gran escala y costo efectivo pero con consultas más lentas.
Almacén de Datos

Contiene datos estructurados, agregados y listos para negocios.
Usado por analistas y herramientas de BI.
Optimizado para consultas SQL y reportes.
Base de Datos Analítica

Diseñada para consultas analíticas rápidas sobre datos estructurados.
Usada por equipos de producto y analistas.
Ejemplos incluyen ClickHouse y BigQuery.
Almacén de Características

Almacena características precomputadas y versionadas listas para entrenamiento y servicio.
Usado por ingenieros de ML y servicios de inferencia.
Previene discrepancias entre entrenamiento y servicio usando las mismas características en producción.
Cómo la Carga Impacta tu Flujo de Trabajo de ML
Elegir el destino de carga correcto asegura que tus datos sean:

Accesibles: Los equipos y sistemas adecuados pueden acceder a los datos.
Consistentes: Las características usadas en entrenamiento coinciden con las usadas en inferencia.
Eficientes: La recuperación de datos se ajusta a las necesidades de velocidad y escala.
Por ejemplo, cargar datos en un almacén de características permite que tu modelo use exactamente las mismas características durante el entrenamiento y las predicciones en vivo, evitando errores silenciosos causados por datos desajustados.

Resumen
La carga no es solo guardar datos; es colocar estratégicamente tus datos transformados donde pueden ser más efectivos. Entender esta etapa te ayuda a construir canalizaciones de ML robustas y escalables.

02.1 Explorando Destinos de Datos
En la canalización ETL, una vez que los datos se transforman, deben cargarse en un sistema que se adapte a las necesidades de tu flujo de trabajo de aprendizaje automático. Elegir el destino de datos correcto asegura que tus datos sean accesibles, consistentes y eficientes para el entrenamiento y la inferencia.

Los Cuatro Principales Destinos de Datos
1. Lago de Datos
Qué almacena: Datos en bruto y semi-procesados en cualquier formato (CSV, JSON, Parquet, imágenes).
Quién lo usa: Ingenieros de datos y trabajos de entrenamiento ML por lotes.
Estilo de consulta: Procesamiento por lotes usando herramientas como Spark, Athena o Hive.
Relevancia para ML: Ideal para almacenar grandes conjuntos de datos históricos de forma económica; recuperación más lenta pero flexible.
Ejemplo: Spotify almacena grandes registros de interacción de usuarios en lagos de datos para entrenamiento de modelos offline.

2. Almacén de Datos
Qué almacena: Datos empresariales estructurados, limpios y agregados.
Quién lo usa: Analistas y herramientas de BI.
Estilo de consulta: Consultas SQL optimizadas para reportes e ingeniería de características.
Relevancia para ML: Excelente para características derivadas pero menos adecuado para datos de entrenamiento en bruto.
Ejemplo: Instagram agrega métricas diarias de interacción de usuarios en un almacén de datos.

3. Base de Datos Analítica
Qué almacena: Datos estructurados optimizados para consultas analíticas rápidas (orientadas a columnas).
Quién la usa: Equipos de producto y analistas de datos.
Estilo de consulta: Consultas analíticas rápidas y ad-hoc.
Relevancia para ML: Útil para ingeniería iterativa de características y exploración rápida de datos.
Ejemplos: ClickHouse, BigQuery.

4. Tienda de Características
Qué almacena: Características precomputadas y versionadas listas para entrenamiento y servicio.
Quién la usa: Ingenieros de ML, canalizaciones de entrenamiento de modelos y servicios de inferencia.
Relevancia para ML: Previene la desviación entre entrenamiento y servicio asegurando que se usen las mismas características en producción.
Ejemplo: Twitter usa tiendas de características para servir características de usuario en tiempo real para modelos de ranking.

Elegir el Destino de Datos Correcto
Tu elección depende de factores como patrones de acceso, requisitos de latencia y costo. Aquí hay una guía simple de decisión:

python
if real_time_inference_needed:
    use_feature_store()
elif fast_ad_hoc_queries_needed:
    use_analytics_database()
elif structured_business_data_needed:
    use_data_warehouse()
else:
    use_data_lake()
Resumen
Lagos de Datos son flexibles y rentables para grandes conjuntos de datos en bruto.
Almacenes de Datos proporcionan datos estructurados y listos para negocios para reportes e ingeniería de características.
Bases de Datos Analíticas ofrecen consultas rápidas e interactivas para exploración.
Tiendas de Características aseguran consistencia entre características de entrenamiento e inferencia, crítico para ML en producción.
Seleccionar el sistema destino apropiado es clave para construir canalizaciones de ML eficientes y confiables.

04.0 Tu Pipeline Está Listo
¡Felicidades! Has construido un pipeline robusto de transformación de datos, una habilidad crítica que convierte datos crudos y desordenados en una base confiable para modelos de aprendizaje automático. Este pipeline es más que solo código: es la columna vertebral de sistemas de ML confiables y de alto rendimiento.

Lo Que Has Logrado
Dominaste el pipeline ETL: Entendiendo las etapas de Extracción, Transformación y Carga, con un enfoque en la transformación.
Aprendiste seis operaciones clave de transformación: Limpieza, validación, normalización, enriquecimiento, deduplicación y reglas de negocio.
Construiste un pipeline real de transformación en Python: Aplicando estas operaciones para preparar conjuntos de datos.
Seleccionaste objetivos de carga apropiados: Sabiendo dónde debe residir la data limpia para entrenamiento e inferencia.
Por Qué Esto Importa
Los datos limpios y bien estructurados son la base que determina el techo de tu modelo. Ninguna cantidad de ajuste de modelo o algoritmos sofisticados puede compensar una mala calidad de datos. Tu pipeline asegura que los datos que alimentan tus modelos sean precisos, consistentes y significativos.

/.learn/assets/1bd75fb9-8d17-46f1-96f1-83e3320297fd.png

Próximos Pasos
Aplica tu pipeline: Úsalo para preparar datos para tus propios proyectos de ML.
Explora feature stores: Aprende cómo servir características de manera consistente en entrenamiento e inferencia.
Sumérgete en el entrenamiento de modelos: Usa tus datos limpios para construir y evaluar modelos de aprendizaje automático.
Sigue aprendiendo: Consulta recursos como la documentación de pandas y scikit-learn, y libros como "Designing Machine Learning Systems" de Chip Huyen.
Recursos
documentación de pandas
preprocesamiento en scikit-learn
Feast feature store
"Designing Machine Learning Systems" de Chip Huyen (especialmente capítulos sobre ingeniería de características)
Recuerda, la preparación de datos puede parecer poco glamorosa, pero es donde la mayoría de los proyectos de ML tienen éxito o fracasan. Dominarla te da una ventaja poderosa como desarrollador y practicante de datos. Tu viaje hacia insights basados en datos apenas comienza: sigue construyendo, experimentando y aprendiendo.
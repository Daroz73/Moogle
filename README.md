# Moogle

Moogle es un motor de búsqueda de documentos de texto construido en Python, con una interfaz gráfica hecha con [Flet](https://flet.dev/). Indexa una carpeta de documentos, calcula pesos **TF-IDF** para cada término y responde consultas ordenando los documentos por **similitud de coseno** con la búsqueda.

## Características

- Indexación de una carpeta de documentos `.txt`.
- Preprocesamiento de texto: tokenización, filtrado de preposiciones, artículos y conjunciones en español.
- Cálculo de frecuencia de término (TF), frecuencia inversa de documento (IDF) y vectores de peso TF-IDF por documento.
- Ranking de resultados por similitud de coseno entre la consulta y cada documento.
- Interfaz de escritorio con Flet: caja de búsqueda, botones de buscar/limpiar y tarjetas de resultado con fragmento de contexto resaltado.

## Estructura del proyecto

```
Moogle/
├── main.py                # Punto de entrada, arma la interfaz de Flet
├── Engine/
│   ├── document.py        # Modelo de un documento indexado (words, tf, contenido)
│   ├── library.py         # Colección de documentos + índice (idf, vectores)
│   ├── query.py           # Modelo de una consulta de búsqueda
│   ├── engine.py           # Cálculo de similitud y ranking de resultados
│   └── utils.py            # Tokenización y utilidades de texto
├── UI/
│   └── ui_utils.py         # Renderizado de resultados y diálogos en Flet
├── Content/                 # Carpeta de documentos a indexar (no incluida)
├── requirements.txt
└── README.md
```

> Los imports del proyecto (`from Engine.library import Library`, `from UI.ui_utils import UI_Utils`, etc.) asumen esta estructura de carpetas `Engine/` y `UI/` con un `__init__.py` en cada una.

## Instalación

1. Cloná o descargá el proyecto.
2. Creá un entorno virtual (recomendado):
   ```bash
   python -m venv venv
   source venv/bin/activate      # Linux/Mac
   venv\Scripts\activate         # Windows
   ```
3. Instalá las dependencias:
   ```bash
   pip install -r requirements.txt
   ```
4. Colocá los documentos `.txt` a indexar dentro de la carpeta `Content/` (o ajustá la ruta `FOLDER` en `main.py`).

## Uso

```bash
python main.py
```

Esto abre la ventana de la aplicación Flet. Escribí una consulta en el campo de búsqueda y presioná **Search** para ver los documentos más relevantes, ordenados de mayor a menor similitud. **Clear** vacía los resultados mostrados.

## Cómo funciona (resumen técnico)

1. **Indexación** (`Library` + `Document`): cada documento se lee, se tokeniza (`Utils.div_in_words`) y se cuentan sus palabras. Se calcula el TF de cada término respecto a la palabra más frecuente del documento.
2. **IDF**: por cada término se calcula `log10(N / n_i)`, donde `N` es el total de documentos y `n_i` la cantidad de documentos que contienen ese término.
3. **Vectorización**: cada documento se representa como un vector disperso `{término: tf * idf}`.
4. **Consulta** (`Query`): se tokeniza igual que los documentos y se pondera con un suavizador `a` para evitar penalizar términos poco frecuentes en la consulta.
5. **Ranking** (`Engine`): se calcula la similitud de coseno entre el vector de la consulta y el de cada documento, y se ordenan los resultados de mayor a menor similitud.

## 👤 Autor

**Dayan Rodríguez Pérez**
Estudiante de Ciencias de la Computación,
Universidad de La Habana

## Licencia

MIT License

Copyright (c) 2026 Dayan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
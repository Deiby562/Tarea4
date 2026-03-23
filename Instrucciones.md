# Tarea: Transformaciones de Intensidad en Imágenes

**Curso:** Visión por Computador <br>
**Objetivo:** Analizar el efecto de transformaciones puntuales (lineales y no lineales) sobre imágenes en escala de grises y en color (RGB).

---

## Instrucciones generales

* Utilice Python (OpenCV, NumPy, Matplotlib).

* En cada ejercicio:

  * Muestre la imagen original y la transformada
  * Muestre histogramas (por canal en RGB)
  * Incluya una **interpretación breve**
* En el repositorio:

    * Incluya un README suficientemente descriptivo de la actividad realizada. El README debe describir la estructura del repositorio, los detalles para la ejecución del código, y el contenido general de la actividad.
    * Desarrolle los ejercicios en un Jupyter Notebook. Asegúrese que los ejercicios se muestren apropiadamente en la versión entregada.
 * Use funciones o clases en archivos .py si lo considera apropiado para mejorar la presentación del Jupyter Notebook.
 * Describa y categorice en un nivel (ALTO, MEDIO, BAJO o NINGUNO) el uso de herramientas de inteligencia artificial para el desarrollo de la tarea.

---

# Parte 1: Transformaciones lineales (escala de grises)

---

### **Ejercicio 1: Transformación lineal básica**

Implemente:

$$
I' = aI + b
$$

* Pruebe al menos 3 combinaciones de (a) y (b)

**Preguntas:**

* ¿Cómo afecta (a) el contraste?
* ¿Cómo afecta (b) el brillo?

---

### **Ejercicio 2: Saturación de valores**

* Analice qué ocurre cuando los valores transformados salen del rango ([0,255])
* Compare:

  * Clipping
  * Normalización

**Pregunta:**

* ¿Dónde se pierde información y por qué?

---

### **Ejercicio 3: Transformación por tramos**

Implemente una función por partes (piecewise) que:

* Oscurezca intensidades bajas
* Mantenga intensidades medias
* Aumente intensidades altas

**Pregunta:**

* ¿Cómo cambia la distribución del histograma?

---

### **Ejercicio 4: Inversión de intensidades**

$$
I' = 255 - I
$$

**Preguntas:**

* ¿Qué tipo de imágenes se benefician de esta transformación?
* ¿Qué ocurre con el histograma?

---

# Parte 2: Transformaciones no lineales (Gamma)

---

### **Ejercicio 5: Corrección gamma**

Implemente:

$$
I' = c \cdot I^\gamma
$$

* Pruebe:

  * $\gamma < 1$
  * $\gamma > 1$

**Pregunta:**

* Relacione el valor de gamma con la percepción visual (zonas oscuras vs claras)

---

### **Ejercicio 6: Gamma vs transformación lineal**

* Encuentre una transformación lineal que “aproxime” visualmente una transformación gamma

**Pregunta:**

* ¿Por qué la transformación gamma no puede representarse exactamente como una transformación lineal?

---

### **Ejercicio 7: Mejora de imágenes oscuras**

* Tome una imagen oscura
* Compare:

  * Transformación lineal
  * Corrección gamma

**Pregunta:**

* ¿Cuál método conserva mejor los detalles en sombras?

---

# Parte 3: Transformaciones en imágenes RGB

---

## Nota conceptual

En una imagen RGB, cada píxel está compuesto por tres canales: **R, G y B**.

Las transformaciones vistas anteriormente (lineales y gamma) pueden aplicarse:

* A toda la imagen (escala de grises), o
* **De manera independiente a cada canal**

Esto permite modificar no solo el brillo y contraste, sino también el color de la imagen.

---

### **Ejercicio 8: Transformación lineal independiente por canal**

Aplique:

$$
R' = a_R R + b_R,\quad
G' = a_G G + b_G,\quad
B' = a_B B + b_B
$$

* Use diferentes parámetros para cada canal

**Preguntas:**

* ¿Cómo cambian los colores globales de la imagen?
* ¿Qué canal domina la apariencia final?

---

### **Ejercicio 9: Transformación sobre un solo canal**

Aplique una transformación lineal únicamente al canal rojo:

$$
R' = aR + b,\quad G' = G,\quad B' = B
$$

* Pruebe distintos valores de (a) y (b)

**Preguntas:**

* ¿Cómo cambia la tonalidad de la imagen?
* ¿Qué ocurre si (a > 1) o (b > 0)?

---

### **Ejercicio 10: Eliminación de un canal**

* Fije uno de los canales en cero (por ejemplo (R = 0))

**Preguntas:**

* ¿Qué colores desaparecen?
* ¿Qué combinaciones de colores permanecen?

---

### **Ejercicio 11: Corrección gamma por canal**

Aplique distintos valores de gamma a cada canal:

$$
R' = R^{\gamma_R},\quad
G' = G^{\gamma_G},\quad
B' = B^{\gamma_B}
$$

**Preguntas:**

* ¿Qué ocurre con la tonalidad global?
* ¿Se generan dominancias de color?

---

### **Ejercicio 12: Intercambio de canales**

* Intercambie canales:

  * $R \leftrightarrow B$
  * $R \leftrightarrow G$

**Preguntas:**

* ¿Cómo cambia la interpretación visual de la escena?
* ¿Qué revela esto sobre la representación RGB?

---

### **Ejercicio 13: Conversión a escala de grises vs manipulación RGB**

* Compare:

  * Convertir a escala de grises
  * Manipular canales RGB directamente

**Pregunta:**

* ¿Qué información se pierde al convertir a escala de grises?

---

### **Ejercicio 14: Análisis de histogramas por canal**

* Grafique histogramas de R, G y B
* Luego aplique una transformación distinta a cada canal

**Preguntas:**

* ¿Cómo se desplaza cada histograma?
* ¿Cómo se relaciona esto con el color percibido?

---

### **Ejercicio 15: Diseño de estilo visual**

Diseñe una transformación que produzca un efecto específico:

* Imagen “cálida”
* Imagen “fría”
* Alto contraste

**Pregunta:**

* Justifique los parámetros usados en cada canal

---
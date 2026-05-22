# Sistema de Encriptación Clásica en Python

Este proyecto es una aplicación interactiva por consola desarrollada en Python que permite cifrar y descifrar mensajes utilizando cinco métodos criptográficos clásicos. Es una herramienta ideal para comprender los fundamentos de la criptografía simétrica, la sustitución, la transposición y el uso de álgebra lineal en el cifrado de información.

## 🚀 Características y Métodos Soportados

El sistema implementa los siguientes algoritmos de cifrado:

1. **Método Normal (Cifrado Aditivo con Clave)**
   * **Alfabeto:** Español (28 caracteres: `A-Z`, `Ñ` y espacio).
   * **Funcionamiento:** Desplaza los caracteres del mensaje original sumando (o restando al descifrar) los valores de una clave de texto extendida de manera cíclica.

2. **Método Hill**
   * **Alfabeto:** `ABCDEFGHIJKLMNÑOPQRSTUVWXYZ ` (28 caracteres + espacio).
   * **Funcionamiento:** Cifrado de sustitución poligráfica que utiliza una matriz clave de **2x2** o **3x3** números.
   * **Particularidad:** Calcula de forma interna determinantes, inversas de matrices y multiplicación de matrices. Si el determinante de la matriz es igual a 0, el sistema avisa que no es invertible y no permitirá la operación.

3. **Método Vigenère**
   * **Alfabeto:** Inglés estándar (26 caracteres: `A-Z`, sin Ñ ni espacios).
   * **Funcionamiento:** Cifrado por sustitución polialfabética que utiliza una clave de texto que se repite a lo largo de la longitud del mensaje.

4. **Método Gronsfeld**
   * **Alfabeto:** Inglés estándar (`A-Z`, sin Ñ ni espacios).
   * **Funcionamiento:** Similar a Vigenère, pero emplea una **clave numérica**. Cada dígito de la clave define un valor de desplazamiento predefinido a través de la secuencia interna `DESPLAZAMIENTO_GRONSFELD`.

5. **Método Bífido**
   * **Alfabeto:** Inglés estándar (`A-Z`, sin espacios, donde la `J` se trata como una `I`).
   * **Funcionamiento:** Combina sustitución y transposición mediante una matriz fija de **5x5** (Cuadrado de Polibio). Traduce cada letra en sus coordenadas (fila, columna), las fracciona, y luego reconstruye parejas para obtener el texto cifrado.

---

## 🛠️ Requisitos

* **Python 3.x** instalado en el sistema.
* No requiere de librerías externas o dependencias de terceros (utiliza exclusivamente módulos estándar de Python).

---

## 💻 Instrucciones de Uso

Para ejecutar el programa, abre tu terminal en la raíz del proyecto y ejecuta el siguiente comando:

```bash
python encriptacion.py
```

### Flujo del Programa

1. **Menú Principal:** Selecciona el método que deseas probar (1 al 5) o ingresa `0` para salir.
2. **Operación:** Selecciona si deseas **Cifrar (1)** o **Descifrar (2)**.
3. **Parámetros de Entrada:** El programa te guiará pidiendo los datos necesarios según el método seleccionado:
   * **Mensaje:** El texto que se va a procesar.
   * **Clave:** Dependiendo del método, puede ser una palabra (Normal, Vigenère), una secuencia de números separados por comas (Hill) o una clave numérica (Gronsfeld).
4. **Resultado:** Se imprimirá el mensaje procesado en un recuadro destacado y luego podrás presionar `ENTER` para volver al menú.

---

## 📂 Estructura del Proyecto

* [encriptacion.py](file:///c:/Users/BKO/Documents/Git/encriptacion/encriptacion.py): Script principal que contiene las funciones de cifrado/descifrado, la lógica de álgebra matricial personalizada y el bucle del menú interactivo.
* [README.md](file:///c:/Users/BKO/Documents/Git/encriptacion/README.md): Este archivo con la documentación del proyecto.

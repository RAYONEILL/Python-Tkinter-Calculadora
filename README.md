# 🧮 Calculadora Gráfica Básica con Tkinter

Una aplicación de escritorio (GUI) simple que realiza las cuatro operaciones aritméticas básicas (Suma, Resta, Multiplicación, División). Este proyecto fue desarrollado para practicar la gestión de *widgets* y la lógica de eventos en la biblioteca Tkinter de Python.

## 📌 Contenido

- [Vista Previa](#-vista-previa)
- [Tecnologías](#-tecnologías)
- [Funcionalidades](#-funcionalidades)
- [Instalación y Ejecución](#-instalación-y-ejecución)
- [Lo Aprendido](#-lo-aprendido)

---

## ✨ Vista Previa

[**¡IMPORTANTE!** Reemplaza este texto por una captura de pantalla o un GIF.]

![Captura de pantalla de la calculadora en funcionamiento](assets/screenshot_calculadora.png)

*(Si no sabes dónde guardar la imagen, crea una carpeta llamada `assets` dentro de tu repositorio y sube la imagen allí.)*

---

## 🛠️ Tecnologías

Este proyecto está construido exclusivamente con:

* **Python 3.x:** El lenguaje de programación principal.
* **Tkinter:** La librería estándar de Python para crear interfaces gráficas de usuario (GUI).

---

## ✅ Funcionalidades

* Soporte para operaciones de suma (+), resta (-), multiplicación (*) y división (/).
* Botón para limpiar (Clear) la pantalla.
* Manejo de entrada numérica y puntos decimales.

---

## 🚀 Instalación y Ejecución

Sigue estos pasos para tener una copia local y funcionando:

1.  **Clonar el repositorio:**
    ```bash
    git clone [https://github.com/](https://github.com/)[Tu-Usuario]/Calculadora-Python-Tkinter.git
    cd Calculadora-Python-Tkinter
    ```

2.  **Ejecutar el programa:**
    Dado que Tkinter generalmente viene incluido con la instalación estándar de Python, no se requieren dependencias adicionales. Simplemente ejecuta el archivo principal:
    ```bash
    python calculadora.py  # Asegúrate de usar el nombre de tu archivo .py
    ```

---

## 🧠 Lo Aprendido

Al construir este proyecto, puse en práctica los siguientes conceptos de programación y diseño GUI:

* **Gestión de Eventos:** Cómo vincular la pulsación de un botón (evento) a una función específica en Python (ej: la función `suma`).
* **Manejo de Estado (State Management):** Mantener el seguimiento del número actual y el operador previo.
* **Layout Managers:** Utilicé el gestor de geometría `grid()` de Tkinter para organizar los botones de manera responsiva, simulando una disposición de calculadora real.

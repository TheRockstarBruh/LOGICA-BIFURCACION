# Proyecto Módulo 2: Lógica de Bifurcación en Python

Este proyecto reúne dos ejercicios prácticos desarrollados en Python para aplicar estructuras de control condicionales, ciclos de validación y manejo de colecciones básicas (listas y tuplas), integrados dentro de un menú interactivo en consola.

##Funcionamiento del programa

El script `RICARDO_LLERA_proyectoM2.py` presenta un menú principal con tres opciones:

1. **Validación de longitud de palabra:** Solicita una palabra al usuario y evalúa con `len()` si tiene entre 4 y 8 caracteres. Si no cumple, indica si faltan o sobran letras y guarda cada intento en una lista hasta que se ingresa una palabra válida.
2. **Identificación de cuadrante:** Pide las coordenadas `X` y `Y`, convierte las entradas a números decimales (`float`) y determina a cuál de los cuatro cuadrantes pertenece el punto usando una tupla. Rechaza el valor `0` y maneja errores de captura con bloques `try-except` si se ingresan letras.
3. **Salir:** Termina la ejecución del ciclo principal.

##Cómo ejecutarlo

1. Descarga o clona el archivo `RICARDO_LLERA_proyectoM2.py`.
2. Abre una terminal en la carpeta donde guardaste el archivo.
3. Ejecuta el comando:
   ```bash
   python RICARDO_LLERA_proyectoM2.py


# Reflexión sobre el aprendizaje

Integrar estructuras de control como if-elif-else y ciclos while cambió la forma en que planteo la solución de problemas. Al principio pensaba el código de manera lineal, pero al implementar validaciones entendí que hay que anticipar los errores del usuario (como dejar campos en cero o meter texto donde van números) para evitar que el programa se rompa. Además, usar listas para llevar un historial y tuplas para datos fijos como los cuadrantes me ayudó a organizar mejor la información sin repetir código innecesario.

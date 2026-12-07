# Generador seguro de contraseñas

Proyecto universitario — Aprendizaje Autónomo 2, Lógica de Programación.
UIDE, Ingeniería en Sistemas de Información.
Estudiante: Anthony Cruz T. · Profesora: Lilian Marlene Aman Ramos.

## Qué hace
Pide la longitud de la contraseña (de 4 a 20), pregunta si incluye mayúsculas, minúsculas, números y símbolos, genera la contraseña y dice si es débil, media o fuerte. Pregunta si se quiere generar otra o salir.

## Cómo ejecutarlo
1. Tener Python instalado (se usó Python 3).
2. Abrir la carpeta en Visual Studio Code.
3. Ejecutar: `python generador_contrasenas.py` (en algunos equipos: `python3 generador_contrasenas.py`)
4. Responder las preguntas en pantalla con `s` o `n`.

## Archivos del repositorio

- `generador_contrasenas.py` — código fuente del avance.
- `Autonomo2.rap` — diagrama de flujo en RAPTOR con todo el proceso de la solución.
- `evidencias/` — capturas de las pruebas realizadas en RAPTOR y Python.

## Videos de presentación

Los videos se encuentran alojados en GitHub Releases debido al tamaño de los archivos originales.

- [Video 1 — Presentación del proyecto y diagrama de flujo en RAPTOR](https://github.com/acruzuide/generador-seguro-contrasenas/releases/download/v0.1.0/video-1-diagrama-de-flujo.mp4)
- [Video 2 — Avance de codificación y demostración funcional en Python](https://github.com/acruzuide/generador-seguro-contrasenas/releases/download/v0.1.0/video-2-avance-de-codificacion.mp4)

[Consultar la publicación completa de los videos](https://github.com/acruzuide/generador-seguro-contrasenas/releases/tag/v0.1.0)

## Alcance de este avance
Usa solo lo estudiado hasta ahora: variables y tipos de datos, condicionales `if/elif/else`, operadores lógicos `and/or/not`, bucles `while/for`, sangría, comentarios y entrada/salida. **No** usa listas, tuplas, diccionarios ni funciones propias: esos temas aún no se han visto y con ellos se hará la solución integral después, como indicó la profesora.

El rango de longitud de 4 a 20 caracteres es una decisión del alcance académico de este avance: 4 es el mínimo para que el ejercicio tenga sentido y 20 es el máximo que elegí, porque 32 me parecía demasiado. No es un estándar de seguridad.

## Posición personal
Elegí el generador seguro de contraseñas porque me interesa la ciberseguridad. Bajé la longitud máxima de 32 a 20 porque 32 caracteres me parecía demasiado. Quiero entender cada línea del código para poder explicarla en los videos, no solo que el programa funcione.

## Decisiones y alternativas
- Se usa el módulo `secrets` y no `random`, porque `random` es para juegos y simulaciones y `secrets` está pensado para contraseñas y datos sensibles.
- Si no se elige ningún tipo de carácter, el programa usa solo minúsculas y avisa, en vez de fallar o generar una contraseña vacía.
- En Raptor la posición se calcula como `floor(random * length_of(pool)) + 1` porque Raptor numera los caracteres desde 1; en Python el código usa `secrets.randbelow(len(pool))` porque Python numera desde 0. La lógica es la misma: elegir una posición válida dentro del grupo de caracteres. La diferencia es que la función `random` de Raptor es aleatoriedad de simulación, mientras que `secrets` es aleatoriedad criptográficamente segura; por eso el programa final usa `secrets`.

## Pruebas realizadas
- Fuerte: longitud 15 con los 4 tipos en Raptor; longitud 13 con los 4 tipos en Python.
- Media: longitud 10 con 2 tipos en Raptor y en Python.
- Débil: longitud 6 en Raptor; longitud 7 en Python.
- Respaldo: sin elegir ningún tipo, longitud 12 en Raptor y longitud 8 en Python; en ambos casos usa solo minúsculas y el nivel es débil.
- Fuera de rango: en Raptor se probó 25; en Python se probaron 25, 3, 22 y 21. En todos los casos el programa muestra el mensaje de error y vuelve a preguntar sin cerrarse.

## Evidencias
Capturas de las pruebas, en Raptor y en Python.

En Raptor:

![Fuerte en Raptor: longitud 15, 4 tipos](evidencias/raptor-fuerte.jpg)

![Media en Raptor: longitud 10, 2 tipos](evidencias/raptor-media.jpg)

![Débil en Raptor: longitud 6](evidencias/raptor-debil.jpg)

![Respaldo en Raptor: longitud 12, sin tipos](evidencias/raptor-respaldo.jpg)

![Fuera de rango en Raptor: longitud 25](evidencias/raptor-fuera-de-rango.jpg)

En Python:

![Fuerte en Python: longitud 13, 4 tipos](evidencias/python-fuerte.jpg)

![Media en Python: longitud 10, 2 tipos](evidencias/python-media.jpg)

![Débil en Python: longitud 7, 2 tipos](evidencias/python-debil.jpg)

![Respaldo en Python: longitud 8, sin tipos](evidencias/python-respaldo.jpg)

![Fuera de rango en Python: 25, 3, 22 y 21](evidencias/python-fuera-de-rango.jpg)

## Competencias aplicadas
Variables y tipos de datos, condicionales `if/elif/else`, operadores lógicos `and/or/not`, bucles `while` y `for`, entrada y salida por consola, y comentarios en las partes importantes del código.

## Limitaciones conocidas
- Si se escribe algo que no es un número en la longitud, el programa se detiene con un error (la validación de ese caso queda para la siguiente etapa).
- La contraseña generada no se guarda en ningún archivo.
- La clasificación débil/media/fuerte es orientativa: depende solo de la longitud elegida y de cuántos tipos se eligieron, no analiza la contraseña generada en sí. Además, elegir los cuatro tipos no garantiza que cada tipo aparezca en cada contraseña, porque la elección de cada carácter es aleatoria.

## Conclusiones
El avance cumple las 5 funcionalidades: longitud de 4 a 20, elección de los cuatro tipos de caracteres, generación, nivel débil/media/fuerte y opción de generar otra o salir. El programa funciona en Python y en Raptor, con los tres niveles de seguridad probados y con la validación de la longitud comprobada. Queda pendiente la solución integral con listas, tuplas, diccionarios y funciones, y la validación de escribir una letra en la longitud.

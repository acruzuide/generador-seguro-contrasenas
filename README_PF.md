# Generador Seguro de Contraseñas

**Proyecto Integrador:** El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas.

## Panorama general

- **Tema:** Seguridad digital en la vida cotidiana: generación de contraseñas seguras.
- **Problemática que resuelve:** Las personas reutilizan claves cortas y predecibles (datos personales, patrones repetidos) porque crear contraseñas largas e impredecibles a mano es difícil. Eso facilita el acceso no autorizado a sus cuentas de banca, correo, redes sociales y plataformas educativas.
- **Objetivo:** Desarrollar un sistema en Python que genere contraseñas seguras según la longitud y los tipos de caracteres que elija el usuario, clasifique su nivel de seguridad y registre el historial de la sesión.
- **Objetivos cumplidos:** generación con aleatoriedad criptográfica (`secrets`), validación de entradas sin que el programa se caiga, respaldo automático si no se elige ningún tipo de carácter, clasificación débil/media/fuerte e historial de la sesión, integrando listas, tuplas, diccionarios y funciones.
- **Versión de Python:** Python 3.15.2 (64 bits).
- **Sistema operativo de desarrollo:** Windows.
- **Entorno y herramientas:** Visual Studio Code para programar y probar; GitHub como versionador y repositorio público.
- **Diagramas:** diagrama de flujo elaborado en Raptor (`Autonomo2.rap`, del avance) y diagramas finales de funcionalidad y arquitectura (`diagramas_funcionalidad_arquitectura.png`).

## Integrantes

- Anthony Cruz T. — Ingeniería en Sistemas de Información, UIDE
- Asignatura: Lógica de Programación
- Docente: Lilian Marlene Aman Ramos

## Objetivo del sistema

Crear contraseñas seguras e impredecibles según la longitud y los tipos de caracteres que el usuario elija, clasificar su nivel de seguridad y registrar el historial de la sesión, como respuesta a la reutilización de claves cortas y predecibles en la vida digital.

## Descripción de funcionalidades

- Longitud configurable de 4 a 20 caracteres, con validación de entradas (acepta solo enteros en el rango; si el usuario escribe letras o un número fuera de rango, solicita de nuevo sin caerse).
- Selección de tipos de caracteres: mayúsculas, minúsculas, números y símbolos.
- Respaldo automático: si no se elige ningún tipo, se usan solo minúsculas y se avisa al usuario.
- Generación con aleatoriedad criptográfica mediante el módulo `secrets` de Python (no `random`).
- Clasificación del nivel de seguridad: **débil** (longitud menor que 8 o un solo tipo), **fuerte** (longitud de 12 o más y los cuatro tipos) y **media** en los demás casos.
- Generar otra contraseña o salir, con historial de la sesión al finalizar.
- **Valor agregado — ventana gráfica con Tkinter** (`generador_contrasenas_gui.py`): la misma lógica en una ventana interactiva con campo de longitud, casillas para los tipos de caracteres, botón de generación, nivel de seguridad con color (rojo débil, amarillo media, verde fuerte) e historial visible. Tkinter es la librería nativa de Python para interfaces gráficas.

## Integración de contenidos

- Variables, tipos de datos, entrada y salida.
- Estructuras condicionales (`if / elif / else`) y repetitivas (`while`, `for`).
- Listas: grupos elegidos, pool de caracteres e historial.
- Tuplas: conjuntos fijos de caracteres de cada grupo.
- Diccionarios: `GRUPOS`, configuración elegida y registros del historial.
- Funciones propias: `pedir_longitud()`, `preguntar_si_no()`, `pedir_configuracion()`, `construir_pool()`, `generar_contrasena()`, `clasificar_nivel()` y `main()`.

## Archivos del repositorio

- `generador_contrasenas.py` — código completo del proyecto (versión final integral, consola).
- `generador_contrasenas_gui.py` — versión con ventana gráfica en Tkinter (valor agregado).
- `diagramas_funcionalidad_arquitectura.png` — diagramas de flujo y de arquitectura del sistema.
- `Documento_Proyecto_Integrador_Programacion_AnthonyCruz.docx` — documento del proyecto en Word (también en PDF).
- `Presentacion_Proyecto_Integrador_Programacion.pptx` — presentación final en PowerPoint (también en PDF).
- Evidencias y videos de presentación de las actividades autónomas.

## Cómo ejecutarlo

```bash
python generador_contrasenas.py
python generador_contrasenas_gui.py
```

## Software y aplicaciones utilizadas

- **Python 3** — lenguaje de programación del sistema (módulo estándar `secrets` para la aleatoriedad criptográfica).
- **Visual Studio Code** — entorno de desarrollo donde se escribió y probó el código.
- **GitHub** — control de versiones y publicación del repositorio.
- **Raptor** — diagrama de flujo del avance del proyecto.

## Complicaciones enfrentadas

- **Validación de la longitud:** en el avance, si el usuario escribía letras el programa se caía con un error. En la versión final se resolvió validando la entrada antes de convertirla a entero, de modo que el programa solicita de nuevo sin interrumpirse.
- **Aleatoriedad segura:** el módulo `random` no es adecuado para contraseñas. Se investigó y se adoptó el módulo `secrets`, diseñado para datos sensibles.
- **Caso sin tipos elegidos:** si el usuario no seleccionaba ningún tipo de carácter, no había caracteres para generar. Se implementó un respaldo automático con minúsculas y un aviso claro.
- **Integración de estructuras nuevas:** pasar del avance (variables, condicionales y bucles) a la solución integral exigió reorganizar el código en funciones y usar listas, tuplas y diccionarios sin romper las funcionalidades ya probadas.

## Fecha

13 de diciembre de 2026

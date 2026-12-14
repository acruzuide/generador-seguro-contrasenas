# Generador seguro de contraseñas - Proyecto Integrador (versión final)
# "El impacto de las nuevas tecnologías en la sociedad: desarrollo y
#  proyección de soluciones informáticas"
# Estudiante: Anthony Cruz T. - UIDE, Ingeniería en Sistemas de Información
# Asignatura: Lógica de Programación - Profesora: Lilian Marlene Aman Ramos
#
# Solución integral: integra los contenidos de las cuatro unidades.
#   - Variables, tipos de datos, entrada y salida.
#   - Estructuras lógicas: condicionales y repetitivas (while y for).
#   - Estructuras de datos: TUPLAS (conjuntos fijos de caracteres),
#     DICCIONARIOS (grupos y configuración) y LISTAS (grupos elegidos,
#     pool de caracteres e historial de la sesión).
#   - FUNCIONES propias: cada tarea separada y reutilizable.
#
# Seguridad: se usa el módulo secrets y no random, porque secrets está
# pensado para contraseñas y datos sensibles.

import secrets

# Diccionario: cada clave es el nombre del grupo y cada valor es una
# tupla con sus caracteres. Tupla = colección ordenada que no se modifica.
GRUPOS = {
    "mayúsculas": tuple("ABCDEFGHIJKLMNOPQRSTUVWXYZ"),
    "minúsculas": tuple("abcdefghijklmnopqrstuvwxyz"),
    "números": tuple("0123456789"),
    "símbolos": tuple("!@#$%&*?+-"),
}


def pedir_longitud():
    # Repite la pregunta hasta recibir un número entero entre 4 y 20.
    while True:
        respuesta = input("Longitud de la contraseña (de 4 a 20): ")
        # isdigit() es True solo si el texto son dígitos (sin letras).
        if respuesta.isdigit():
            longitud = int(respuesta)
            if 4 <= longitud <= 20:
                return longitud
        print("La longitud debe ser un número entre 4 y 20. Inténtalo de nuevo.")


def preguntar_si_no(pregunta):
    # Devuelve True si la respuesta es "s" o "S"; False en cualquier otro caso.
    respuesta = input(pregunta)
    return respuesta == "s" or respuesta == "S"


def pedir_configuracion():
    # Diccionario de configuración: nombre del grupo -> True/False.
    configuracion = {}
    # Lista con los nombres de los grupos que el usuario sí eligió.
    elegidos = []
    for nombre in GRUPOS:
        incluye = preguntar_si_no("¿Incluir " + nombre + "? (s/n): ")
        configuracion[nombre] = incluye
        if incluye:
            elegidos.append(nombre)
    # Respaldo: si no eligió ninguno, se usan solo minúsculas.
    if len(elegidos) == 0:
        print("No elegiste ningún tipo. Se usarán solo minúsculas.")
        configuracion["minúsculas"] = True
        elegidos.append("minúsculas")
    return configuracion, elegidos


def construir_pool(elegidos):
    # Lista de caracteres permitidos: se llena grupo por grupo.
    pool = []
    for nombre in elegidos:
        for caracter in GRUPOS[nombre]:
            pool.append(caracter)
    return pool


def generar_contrasena(longitud, pool):
    contrasena = ""
    for i in range(longitud):
        posicion = secrets.randbelow(len(pool))
        contrasena = contrasena + pool[posicion]
    return contrasena


def clasificar_nivel(longitud, tipos):
    if longitud < 8 or tipos == 1:
        return "débil"
    elif longitud >= 12 and tipos == 4:
        return "fuerte"
    else:
        return "media"


def main():
    print("=== Generador seguro de contraseñas ===")
    print("Crea una contraseña con la longitud y los tipos de caracteres que elijas.")
    # Lista de diccionarios: el historial de esta sesión.
    historial = []
    seguir = "s"
    while seguir == "s" or seguir == "S":
        longitud = pedir_longitud()
        configuracion, elegidos = pedir_configuracion()
        pool = construir_pool(elegidos)
        contrasena = generar_contrasena(longitud, pool)
        nivel = clasificar_nivel(longitud, len(elegidos))
        print("Grupos usados:", ", ".join(elegidos))
        print("Tu contraseña es:", contrasena)
        print("Nivel de seguridad:", nivel)
        historial.append({
            "contrasena": contrasena,
            "longitud": longitud,
            "tipos": len(elegidos),
            "nivel": nivel,
        })
        seguir = input("¿Generar otra contraseña? (s/n): ")
    print("Contraseñas generadas en esta sesión:", len(historial))
    for registro in historial:
        print("-", registro["contrasena"], "(" + registro["nivel"] + ")")
    print("Gracias por usar el generador. ¡Hasta luego!")


main()

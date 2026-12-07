# Generador seguro de contraseñas
# Aprendizaje Autónomo 2 - Lógica de Programación
# Estudiante: Anthony Cruz T. - UIDE, Ingeniería en Sistemas de Información
# Profesora: Lilian Marlene Aman Ramos
#
# AVANCE (no es la solución completa): usa solo lo estudiado hasta ahora:
# variables y tipos de datos, condicionales if/elif/else, operadores
# lógicos and/or/not, bucles while/for, sangría, comentarios y
# entrada/salida. Todavía NO usa listas, tuplas, diccionarios ni
# funciones propias: esos temas vienen después y con ellos se hará
# la solución integral.
#
# Decisión de seguridad: se usa el módulo secrets y no random,
# porque random sirve para juegos y simulaciones, mientras que
# secrets está pensado para contraseñas y datos sensibles.

# import secrets: trae el módulo secrets, que sirve para generar
# números al azar de forma segura (para contraseñas).
import secrets

# print: muestra un título en la pantalla.
print("=== Generador seguro de contraseñas ===")
# print: explica al usuario qué hace el programa.
print("Crea una contraseña con la longitud y los tipos de caracteres que elijas.")

# seguir es una variable de texto que controla si el programa se repite.
# Empieza en "s" para que el programa corra al menos una vez.
seguir = "s"

# while: mientras seguir sea "s" o "S", todo lo de adentro se repite.
# or significa "o": basta con que una de las dos sea verdadera.
while seguir == "s" or seguir == "S":
    # longitud es una variable numérica; empieza en 0 para entrar al bucle.
    longitud = 0
    # while: repite la pregunta mientras la longitud esté fuera de 4 a 20.
    # or: si es menor que 4 O mayor que 20, hay que volver a preguntar.
    while longitud < 4 or longitud > 20:
        # input: pregunta al usuario y guarda su respuesta como número.
        # int(...) convierte el texto que escribe en un número entero.
        longitud = int(input("Longitud de la contraseña (de 4 a 20): "))
        # if: si la longitud sigue fuera del rango, avisa al usuario.
        if longitud < 4 or longitud > 20:
            # print: muestra el mensaje de error en la pantalla.
            print("La longitud debe estar entre 4 y 20. Inténtalo de nuevo.")

    # Cada grupo de caracteres es un texto (string) con sus letras.
    # mayusculas guarda las 26 letras mayúsculas.
    mayusculas = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    # minusculas guarda las 26 letras minúsculas.
    minusculas = "abcdefghijklmnopqrstuvwxyz"
    # numeros guarda los 10 dígitos.
    numeros = "0123456789"
    # simbolos guarda los símbolos permitidos.
    simbolos = "!@#$%&*?+-"

    # pool es el texto con todos los caracteres permitidos.
    # Empieza vacío ("") y se va llenando según lo que elija el usuario.
    pool = ""
    # tipos cuenta cuántos grupos eligió el usuario (de 1 a 4).
    # Empieza en 0 porque todavía no eligió ninguno.
    tipos = 0

    # input: pregunta si quiere mayúsculas y guarda la respuesta en
    # la variable respuesta ("s" para sí, "n" para no).
    respuesta = input("¿Incluir mayúsculas? (s/n): ")
    # if: si la respuesta es "s" o "S" (or = o), entra al bloque.
    if respuesta == "s" or respuesta == "S":
        # pool + mayusculas: une el texto de mayúsculas al pool.
        pool = pool + mayusculas
        # tipos + 1: suma 1 al contador porque eligió un grupo más.
        tipos = tipos + 1

    # input: pregunta si quiere minúsculas.
    respuesta = input("¿Incluir minúsculas? (s/n): ")
    # if: si la respuesta es "s" o "S", agrega las minúsculas al pool.
    if respuesta == "s" or respuesta == "S":
        pool = pool + minusculas
        tipos = tipos + 1

    # input: pregunta si quiere números.
    respuesta = input("¿Incluir números? (s/n): ")
    # if: si la respuesta es "s" o "S", agrega los números al pool.
    if respuesta == "s" or respuesta == "S":
        pool = pool + numeros
        tipos = tipos + 1

    # input: pregunta si quiere símbolos.
    respuesta = input("¿Incluir símbolos? (s/n): ")
    # if: si la respuesta es "s" o "S", agrega los símbolos al pool.
    if respuesta == "s" or respuesta == "S":
        pool = pool + simbolos
        tipos = tipos + 1

    # if: si tipos es 0, el usuario no eligió ningún grupo.
    if tipos == 0:
        # print: avisa que se usarán solo minúsculas.
        print("No elegiste ningún tipo. Se usarán solo minúsculas.")
        # pool = minusculas: el pool queda solo con minúsculas.
        pool = minusculas
        # tipos = 1: ahora hay un grupo en uso, para que el nivel
        # de seguridad se calcule bien.
        tipos = 1

    # contrasena es un texto vacío donde se irá armando la contraseña.
    contrasena = ""
    # for: repite el bloque tantas veces como diga longitud.
    # range(longitud) da los números 0, 1, 2... hasta longitud - 1.
    # i es la variable que cuenta las vueltas (0, 1, 2...).
    for i in range(longitud):
        # secrets.randbelow(len(pool)) da un número al azar entre 0 y
        # la cantidad de caracteres del pool menos 1.
        # len(pool) es la cantidad de caracteres que tiene el pool.
        posicion = secrets.randbelow(len(pool))
        # pool[posicion] es el carácter que está en esa posición del pool.
        # Se suma al final de contrasena para ir armándola letra por letra.
        contrasena = contrasena + pool[posicion]

    # if/elif/else: decide el nivel de seguridad según la longitud
    # y la variedad (tipos).
    # if: si la longitud es menor que 8 O solo eligió 1 tipo,
    # la contraseña es débil.
    if longitud < 8 or tipos == 1:
        nivel = "débil"
    # elif: si no es débil y además la longitud es 12 o más Y eligió
    # los 4 tipos, la contraseña es fuerte. and significa "y": las
    # dos condiciones deben ser verdaderas.
    elif longitud >= 12 and tipos == 4:
        nivel = "fuerte"
    # else: si no es débil ni fuerte, queda en media.
    else:
        nivel = "media"

    # print: muestra la contraseña generada.
    print("Tu contraseña es:", contrasena)
    # print: muestra el nivel de seguridad (débil, media o fuerte).
    print("Nivel de seguridad:", nivel)

    # input: pregunta si quiere generar otra contraseña.
    # La respuesta se guarda en seguir y el while de arriba decide
    # si el programa se repite o termina.
    seguir = input("¿Generar otra contraseña? (s/n): ")

# print: mensaje de despedida cuando el programa termina.
print("Gracias por usar el generador. ¡Hasta luego!")

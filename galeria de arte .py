import time
import os

# ============================================
# CONSTANTES Y CONFIGURACIÓN
# ============================================
CARPETA_DATOS = "datos"
GALERIA = []

# Asegurar que la carpeta de datos exista para la persistencia
if not os.path.exists(CARPETA_DATOS):
    os.makedirs(CARPETA_DATOS)

# ============================================
# SECCIÓN 1: MENÚS Y AUXILIARES
# ============================================

def mostrar_menu_principal():
    print("\n" + "="*60)
    print("      GALERÍA DE ARTE ASCII v1.0 ")
    print("     Creado por: [Vanessa y Amalia]")
    print("="*60)
    print("\nGALERÍA:")
    print("1. Patrones Geométricos")
    print("2. Generador de Banner")
    print("3. Marcos Decorativos")
    print("4. Animaciones")
    print("5. Tabla de Multiplicar Visual")
    print("6. Ver/Exportar Galería")
    print("7. Salir")
    print("-" * 60)

def guardar_en_archivo(nombre_archivo, contenido):
    """Guarda el arte generado en la carpeta datos/"""
    ruta = os.path.join(CARPETA_DATOS, f"{nombre_archivo}.txt")
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(contenido)
    GALERIA.append(contenido)
    print(f"\n Arte guardado en: {ruta}")

# ============================================
# SECCIÓN 2: PATRONES GEOMÉTRICOS
# ============================================

def generar_triangulo(altura):
    resultado = ""
    for i in range(1, altura + 1):
        resultado += ("*" * i) + "\n"
    return resultado

def generar_cuadrado(lado):
    resultado = ""
    for i in range(lado):
        if i == 0 or i == lado - 1:
            resultado += ("*" * lado) + "\n"
        else:
            resultado += "*" + (" " * (lado - 2)) + "*" + "\n"
    return resultado

def generar_piramide(altura):
    resultado = ""
    for i in range(1, altura + 1):
        espacios = " " * (altura - i)
        estrellas = "*" * (2 * i - 1)
        resultado += espacios + estrellas + "\n"
    return resultado

def menu_patrones():
    print("\n--- PATRONES GEOMÉTRICOS ---")
    print("1. Triángulo\n2. Cuadrado\n3. Pirámide")
    opc = input("Seleccione: ")
    size = int(input("Tamaño/Altura: "))
    
    arte = ""
    if opc == "1": arte = generar_triangulo(size)
    elif opc == "2": arte = generar_cuadrado(size)
    elif opc == "3": arte = generar_piramide(size)
    
    print("\n" + arte)
    if input("¿Guardar arte? (s/n): ").lower() == 's':
        guardar_en_archivo("patron", arte)

# ============================================
# SECCIÓN 3: TEXTO ARTÍSTICO
# ============================================

def generar_banner(texto):
    ancho = len(texto) + 10
    banner = f"╔{'═' * ancho}╗\n"
    banner += f"║{' ' * ancho}║\n"
    banner += f"║     {texto.upper()}     ║\n"
    banner += f"║{' ' * ancho}║\n"
    banner += f"╚{'═' * ancho}╝\n"
    return banner

def generar_marco(texto, estilo):
    if estilo == 1:
        b1, b2 = "★", "☆"
    else:
        b1, b2 = "#", "#"
    
    linea = b1 * (len(texto) + 4)
    return f"{linea}\n{b2} {texto} {b2}\n{linea}\n"

def generar_tabla(numero):
    tabla = f"╔════════════════════════╗\n"
    tabla += f"║  TABLA DEL {numero:<11} ║\n"
    tabla += f"╠════════════════════════╣\n"
    for i in range(1, 11):
        res = numero * i
        tabla += f"║  {numero} x {i:>2} = {res:>2}          ║\n"
    tabla += f"╚════════════════════════╝\n"
    return tabla

# ============================================
# SECCIÓN 4: ANIMACIONES
# ============================================

def animar_barra_progreso():
    print("\nProcesando...")
    for i in range(0, 101, 5):
        lleno = "█" * (i // 5)
        vacio = "-" * (20 - (i // 5))
        print(f"[{lleno}{vacio}] {i}%", end="\r")
        time.sleep(0.1)
    print("\n¡Completo! ")

def animar_texto_movil(texto):
    for i in range(20):
        print(" " * i + texto, end="\r")
        time.sleep(0.1)
    print("\nAnimación terminada.")

# ============================================
# PROGRAMA PRINCIPAL
# ============================================

def main():
    while True:
        mostrar_menu_principal()
        opcion = input("\nSeleccione una opción (1-7): ")

        if opcion == "1":
            menu_patrones()
        elif opcion == "2":
            t = input("Texto para el banner: ")
            res = generar_banner(t)
            print("\n" + res)
            guardar_en_archivo("banner", res)
        elif opcion == "3":
            t = input("Texto: ")
            e = int(input("Estilo (1 o 2): "))
            res = generar_marco(t, e)
            print("\n" + res)
            guardar_en_archivo("marco", res)
        elif opcion == "4":
            print("1. Barra\n2. Texto Móvil")
            if input(": ") == "1": animar_barra_progreso()
            else: animar_texto_movil(input("Texto: "))
        elif opcion == "5":
            n = int(input("Número de tabla: "))
            res = generar_tabla(n)
            print("\n" + res)
            guardar_en_archivo("tabla", res)
        elif opcion == "6":
            print(f"\n--- Galería Local ({len(GALERIA)} elementos) ---")
            for item in GALERIA: print(item)
        elif opcion == "7":
            print("\n¡Hasta pronto! ")
            break
        
        input("\nPresione Enter para continuar...")

if __name__ == "__main__":
    main()
    
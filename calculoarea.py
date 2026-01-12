import math # Importamos el módulo math para usar pi

def area_circulo(radio):
    #Calcula el area de un circulo.
    return math.pi * radio**2

def area_rectangulo(base, altura):
    #Calcula el area de un rectangulo
    return base * altura

def area_triangulo(base, altura):
    #Calcula el area de un triangulo
    return (base * altura) / 2

def area_cuadrado(lado):
    #Calcula el area de un cuadrado
    return lado ** 2

#Ejemplo

#Area de un circulo
radio = 8
print(f"El área del círculo con radio {radio} es: {area_circulo(radio):.2f}") # .2f para dos decimales

#Area de un Rectangulo
base_rect = 15
altura_rect = 6
print(f"El área del rectángulo con base {base_rect} y altura {altura_rect} es: {area_rectangulo(base_rect, altura_rect)}")

#Area de un triangulo
base_tri = 9
altura_tri = 5
print(f"El área del triángulo con base {base_tri} y altura {altura_tri} es: {area_triangulo(base_tri, altura_tri)}")

#Area de un cuadrado
lado_cuad = 11
print(f"El área del cuadrado con lado {lado_cuad} es: {area_cuadrado(lado_cuad)}")
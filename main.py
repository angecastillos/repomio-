variable_entera = 27 #integer
variable_decimal = 1.58 #coma flotante (float) dobles (double)
variable_texto = "chao mundo" # se conoce como String (str)
variable_booleana = True # se conoce como boolean (bool)
# pararecuperar desde el teclado estos tipos de variables
# realizamos lo siguiente

edad = int(input("ingrese edad:")) # para convertir de str a int int( )
altura = float(input("ingrese altura:")) # para convertir str en float float( )
nombre = input("ingrese su nombre:")
casado = bool(input("¿Esta casado?:")) # para convertir str en un booleando bool()

# crear aplicacion que permita ingresar tres nota y promediarlas

nota1 = float(input("Ingrese nota 1:"))
nota2 = float(input("Ingrese nota 2:"))
nota3 = float(input("Ingrese nota 3:"))

promedio = (nota1 + nota2 + nota3)/3

print("Su promedio es:" , promedio)

if promedio > 4.0 :
    print("Aprobado")
else:
    print("Reprobado")
    
# > mayor , < menor , >= mayor o igual, <= menor o igual, == igual, != distinto
# ! negar

if promedio >= 5.0 :
    print("Buen alumno")
    
if promedio < 4.0 :
    print("Para la otra")
    
if promedio >= 6.0 :
    print("Beca extranjero")
    
if promedio == 7.0 :
    print("Dios")

mensaje = input("Ingrese un mensaje:")
print("largo del mensaje:", len(mensaje))
print("mensaje en mayuscula:",mensaje.upper())
print("mensaje en minusculas:",mensaje.lower())
print("remplazar:",mensaje.replace("a","X"))
print("hola mundo")

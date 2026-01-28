
#Elaborar un programa que contenga un menú de opciones con las diferentes operaciones aritmeticas,
#recopile los datos de dos numeros y envielos a la funcion que realiza la operacion elegida,
#pasando como argumentos los dos numeros que el usuario ingreso, por ultimo, imprima el resultado de la operacion.

#Puede o no repetir el menu de opciones
#Operaciones aritmeticas: +, -, *, /, **


def sumar(num1, num2):
    return num1 + num2

def restar(num1, num2):
    return num1 - num2

def multiplicacion(num1, num2):
    return num1 * num2

def division(num1, num2):
    return num1 / num2

def potencia(num1, num2):
    return num1 ** num2

def pedir_numero():
    while True: #Se usa While True por si da error siga pidiendo el numero correcto
        try:
             num1 = int(input("Digite el primer numero: "))
             num2 = int(input("Digite el segundo numero: "))
             return num1, num2 # Va dentro del Try para que retorne num1 y num2 unicamente si hay datos validos
        except ValueError:
             print("Error: Digite unicamente números.")
         
while True:
    print("\n--- MENU PRINCIPAL ---")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Potencia")
    print("6. Salir")
    
    opcion = input("Seleccione la operación a realizar: ")
    
    
    
    if opcion == "1": #SUMA
        print ("\n                      SUMANDO")
        num1, num2 = pedir_numero() #Asigna los valores obtenido de la funcion pedir_numero a num1 y num2
        print("El resultado de la suma es:", sumar(num1, num2)) #Realiza la suma y muestra el resultado
    
    elif opcion == "2": #RESTA
        print ("\n                      RESTANDO")
        num1, num2 = pedir_numero()
        print("El resultado de la resta es: ",restar(num1, num2))
        
    elif opcion == "3": #MULTIPLICACION
        print ("\n                      MULTIPLICANDO")
        num1 ,num2 = pedir_numero()
        print("El resultado de la multiplicación es: ",multiplicacion(num1, num2)) 
       
    elif opcion == "4": #DIVISION
        print ("\n                      DIVIDIENDO")
        num1, num2 = pedir_numero()
        try:
            print("El resultado de la división es: ",division(num1, num2))
        except ZeroDivisionError:
            print("Error: No se puede dividir entre 0")
               
    elif opcion == "5": #POTENCIA
        print ("\n                      POTENCIA")
        num1, num2 = pedir_numero()
        print("El resultado de la potencia1 es: ",potencia(num1, num2))
        
    elif opcion == "6": #SALIR
        print ("Saliendo del programa")
        break
    
    else:
        print("Opción inválida, digite una opcion valida para continuar.")
        
        
        
        
#Primero pedia la entrada de num1 y num2 en cada opcion del menu, lo modifiqué creando la funcion pedir_numero 
#para llamarlo en cada opcion reutilizando codigo y haciendo que se vea mas limpio
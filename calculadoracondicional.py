print("================================")
print("=======mi calculadora===========")
print("================================")

while True:
    print("")
    print("¿qué operación deseas hacer")
    print("1. sumar")
    print("2. resta")
    print("3. multiplicacion")
    print("4.divicion")
    print("5.salir")

    opcion=input("elige una opción: ")
    if opcion == "1":
        num1= input("ingresa el primer número: ")
        num1=int(num1)
        num2= input("ingresa el segundo número: ")
        num2=int(num2)
        resultado= num1 + num2
        print("el resultado de la suma es: ",num1,"+",num2)

    elif opcion == "2":
        num1=input("ingresa el primer número: ")
        num1=int(num1)
        num2=input("ingresa el primer número: ")
        num2=int(num2)
        print("el resultado de la resta es:",num1-num2)

    elif opcion=="3":
        print("¡gracias por usar la calculadora!")
        break

    else:
        print("opción incorrecta. intenta nuevamente.")

    #aqui podemos agregar mas operaciones;como suma y resta

    print("=====================")
    print("   !hasta pronto¡    ")
    print("=====================")

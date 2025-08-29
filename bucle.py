# n=int(input("ingrese numero a multiplicar : "))
# i=1
# print(f"\n inicando proceso tabla de multiplicar : ")
# while i<=10:
#     print(f"{n} por {i} = {n*i}")
#     i+=1
# print("fin de la tabla ")
# x=5
# while True:
#     x -=1
#     print(x)
#     if x ==0:
#         break
# print("fin ")
# EJERCICIO 1 
# m=0 
# while True:
#     x=int(input("ingrese un numero entero : ")) 
#     if x==0:
#         break
#     m+=x

# print(f"suma total {m}")
#EJERCICIO 2 

# con=""
# while con!="python123":
#     con=input("ingrese la contraseña porfavor : ")
#     print("error digitos no validos ")
# print("correcto contraaseña valida")
#EJERCICIO 3 
# x=""
# f=[]
# while x!="fin":
#     x=input("ingrese un producto para su lista (fin) si quiere finalizar : ")
#     f.append(x)
# print(f"su lista de productos  es {f}")
#25/08/2025
#EJERCICIO 4
# pares = 0
# impares = 0

#EJERCICIO 5
# notas = []
# while True:
#     en=input("ingrese una nota entre 0 y 5 (para salir digite 'salir' : ")
#     if en == "salir":
#         break
#     nota=float(en)
#     if 0 <= nota and nota <=5:
#         notas.append(nota)
# promedio=sum(notas )/ len(notas)
# print(f"las notas son {notas} y su promedio es {promedio}")
#EJERCICIO 6
# n=int(input("ingrese numero a multiplicar : "))
# i=1
# print(f"\n inicando proceso tabla de multiplicar : ")
# while i<=10:
#     print(f"{n} por {i} = {n*i}")
#     i+=1
# print("fin de la tabla ")
#EJERCICIO 7
# secre=13
# while True:
#     se=int(input("adivina el numero entre el 0 y 50 : "))
#     if se > secre:
#         print("un poco mas abajo ")
#     elif se< secre:
#         print("un poco mas arriba ")
#     else:
#         break
# print(f"felicidades el numero era {secre}")
# EJERCICIO 8 
# tup=("piña","manzana","granadilla","lulo")
# while True :
#     fr=input("adivina una de las frutas secretas : ")
#     if fr==tup[0]:
#         break
#     if fr==tup[1]:
#         break
#     if fr==tup[2]:
#         break
#     if fr==tup[3]:
#         break
# print("correcto fruta adivinada")
#EJERCICIO 9  
# dic={
#     "hola":"hello",
#     "dios":"god",
#     "sangre":"blood",
#     "naranja":"orange",
#     "persona":"people"
# }
# while True:
#     fx=input("ingrese una palabra en español  para traduccir a ingles :")
#     if fx in dic:
#         print(f"la traduccion de {fx} es {dic[fx]}")
#     else:
#         print("error palabra no registrada ")
#EJERCICIO 10 
# while True:
#     print("BIENVENIDO A CALCULADORA ")
#     oper=int(input("porfavor escriba el primer numero al que desea realizar operacion : "))
#     print(f"OPICIONES PARA HACER LA OPERACION : \n 1 .suma \n 2 .resta \n 3. multiplicacion \n 4. division \n ")
#     reali=input("ingrese el signo o escriba el nombre de la operacion  a realizar : ")
#     oper1=int(input("porfavor escriba el segundo numero al que desea realizar operacion : "))
#     if reali == "suma" or reali=="+":
#         print(f"resultado de la suma es {oper+oper1}")
#     elif reali=="resta" or reali == "-":
#         print(f"el resultado de la multiplicacion es : {oper-oper1}")
#     elif reali == "multiplicacion" or reali == "*":
#         print(f"su  multiplicacion es : {oper*oper1}")
#     elif reali == "division" or reali == "/":
#         print(f"el resultadode su division es : {oper/oper1}")
#     else:
#         print("error , posible error al digitar la operacion ")
#EJERCICIO 11
# dic={
    
# }
# while True:
#     us=input("ingrese su nombre : ")
#     used=int(input("ingrese su edad : "))
#     con=int(input("¿Desea continuar digitando? \n continuar : 0 \n salir : 1 \n"))
#     dic[us]=used
#     if con == 1:
#         break
# print(dic)
#EJERCICIO 12
# lis=["dorado","esmeralda","berbellon","fuchsia","escarlata"]
# while True:
#     esco=input("ingrese un color que pueda estar en la lista de 5 colores oculta : ")
#     if esco in lis :
#         break
# print(f"correcto , {esco} estaba en la lista")
#EJERCICIO 13 
# w=1
# pot=int(input("ingrese un numero para potencial de 1 a 5 : "))
# while w <=5:
#     print(f"{pot} elevado a {w} es {pot**w}")
#     w+=1
# print("fin ")
#EJERCICIO 14 
# li=[]
# c=0
# print("INGRESE 5 NUMEROS AL CUADRADO ")
# while True:
#     agr=int(input("ingrese un numero para potenciar lo al cuadrado : "))
#     li.append(agr**2)
#     c+=1
#     if c >=5:
#         break
# print(f"los numeros al cuadrado son : \n {li}")
#EJERCICIO 15
# no={

# }
# while True:
#     nom=input("ingrese el nombre del estudiante : ")
#     est=float(input(f"ingrese la notas de {nom} : "))
   
#     no[nom]=est
#     cont=int(input("¿Desea continuar? \n Si : 1 \n No : 0 \n "))
#     if cont == 0 :
#         break
# print(f"Los estudiantes y sus notas quedaron de la siguiente forma  : \n {no}")

numero = int(input("dame un numero: "))
if numero % 2 == 0:
    print("es par")
else:
    print("es impar")
    
    
a = int(input("numero 1: "))
b = int(input("numero 2: "))
c = int(input("numero 3: "))
if a > b and a > c:
    print("el mayor es",a)
elif b > a and b > c:
    print("el mayor es",b)
else:
    print("el mayor es",c)

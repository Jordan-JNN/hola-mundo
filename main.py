edad = int(input("¿edad? "))
if edad >= 18:
    print("eres mayor")
else:
    print("eres menor")


nota = int(input("tu nota es "))
if nota == 10:
    print("eres un genio")
elif nota >= 7:
    print("aprobado")
else:
    print("reprobado")
    
    
nota = int(input("tu nota es: "))
if nota > 10 or nota < 0:
 if nota == 10:
    print("genio")
elif nota >= 7: 
    print(" aprobado")
elif nota >= 5:
    print("casi")
else:
    print("reprobado feo")
    
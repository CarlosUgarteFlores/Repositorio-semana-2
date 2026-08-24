#Leer la nota de un estudiante y decidir si aprobo o su apredixzaje es inicial
from colorama import Fore, Style
grade = int(input("Ingresa la nota: "))
if grade >= 70:
    print(Fore.GREEN +"Usted a aprobado.")
else: 
    print(Fore.RED + "Su aprendizaje es inicial.")
print(Style.RESET_ALL)

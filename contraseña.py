import random
contrasena = "1234567890'¿+´poiuytrewqasdfghjklñ{}-.,mnbvcxz< QWERTYUIOPÑLKJHGGFDDSAZXCVBNM"
longitud = int (input("ingresa la longitud de la contraseña"))
password = ""
for i in range (longitud):
    password += random.choice(contrasena)
print("esta es tu contraseña", password)

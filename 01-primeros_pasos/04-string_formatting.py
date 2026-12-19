text1 = 'Hola'
text2 = "Holaaa"

text3 = '''
Hola,
Mi nombre es Juan
Soy de Colombia
bla bla bla
'''

print(text1)
print(text2)
print(text3)

# Concatenación
name = "Juan"
last_name = "David"
age = 29

# full_name = name + " " + last_name
full_name = f"{name} {last_name}"
message = f"{full_name}, tienes {age} años"
print(message)
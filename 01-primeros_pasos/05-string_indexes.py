name = "Juan David"
print(name)

print(name[0]) # J
print(name[1]) # u

# ¿Cómo obtener la última letra?
print(name[-1])

# [Start:Stop]
# Juan David
# Juan
print(name[0:4])

# [Start:Stop:stepover]
print(name[0:3:2])

# ¿Cómo puedo poner mi nombre al revés?
name = "Juan David"
name_reverse = name[::-1]
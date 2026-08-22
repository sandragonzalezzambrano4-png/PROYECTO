usuario=True
contraseña=False

print("El usuario está registrado", usuario)
print("La contraseña es correcta", contraseña)
print("El usuario puede acceder al sistema", usuario and contraseña)
print("Puede que el usuario tenga acceso al sistema", usuario or contraseña)
print("Contraseña incorrecta", not contraseña)
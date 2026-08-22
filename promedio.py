promedio = 8
asistencia = 90
 
cumple_promedio = promedio >= 9
cumple_asistencia = asistencia >= 80
 
if cumple_promedio or cumple_asistencia:
    print("Si obtiene beca")
else:
    print("No tiene beca")
 
    print("Cumple promedio", cumple_promedio)
    print("Cumple asistencia", cumple_asistencia)
#1 Declarar variables
num_materias : int  # cantidad de materias del alumno
promedio : float  # promedio del último periodo
costo_materia : int = 100 # S/. 100 por materia (constante)
colegiatura_total : float  # num_materias × costo_materia
mitad_cursos : float  # num_materias / 2
descuento : float  # 50% sobre la mitad de cursos
total_pagar : float  # lo que finalmente paga el alumno

#2 Entrada de datos

num_materias = int(input("Ingrese el número de materias: "))
promedio = float(input("Ingrese el promedio del último periodo: "))

#3 Proceso y  #4 Salida
colegiatura_total = num_materias * costo_materia

if promedio >= 18:
# proceso con descuento
    mitad_cursos = num_materias / 2
    descuento = mitad_cursos * costo_materia * 0.50
    total_pagar = colegiatura_total - descuento
    # salida con descuento
    print(f" REPORTE DE COLEGIATURA")
    print(f"Materias cursadas : {num_materias}")
    print(f"Promedio obtenido : {promedio:.2f}")
    print(f"Colegiatura base : S/. {colegiatura_total:.2f}")
    print(f"¡Promedio >= 18! Tiene descuento")
    print(f"Mitad de cursos : {mitad_cursos:.1f} materias")
    print(f"Descuento (50%) : S/. {descuento:.2f}")
    print(f"TOTAL A PAGAR : S/. {total_pagar:.2f}")

else:
    total_pagar = colegiatura_total              
    print(f" REPORTE DE COLEGIATURA")
    print(f"Materias cursadas : {num_materias}")
    print(f"Promedio obtenido : {promedio:.2f}")
    print(f"Promedio < 18. Sin descuento.")
    print(f"TOTAL A PAGAR : S/. {total_pagar:.2f}")



    


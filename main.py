from examenes import *

# Prototipos

patrones = ExamenPatrones("SCD-101", "Patrones de Diseño", "Mtra. Maribel", "A1", "A")
bd = ExamenBaseDatos("SCD-102", "Bases de Datos", "Mtra. Garcia", "B3", "A")
redes = ExamenRedes("SCD-103", "Redes", "Ing. Martinez", "C2", "A")
prog = ExamenProgramacion("SCD-104", "Programacion", "Ing. Torres", "Lab1", "A")
calculo = ExamenCalculo("SCD-105", "Calculo", "Dr. Perez", "D1", "A")
fisica = ExamenFisica("SCD-106", "Fisica", "Dr. Perez", "D2", "A")
ia = ExamenInteligenciaArtificial("SCD-107", "Inteligencia Artificial", "Dr. Luna", "Lab2", "A")
so = ExamenSistemasOperativos("SCD-108", "Sistemas Operativos", "Ing. Morales", "Lab3", "A")

patrones_grupoB = patrones.clone()
patrones_grupoB.cambiar_grupo("B")

patrones_grupoC = patrones.clone()
patrones_grupoC.cambiar_grupo("C")
patrones_grupoC.cambiar_docente("Mtro. Sanchez")

bd_grupoB = bd.clone()
bd_grupoB.cambiar_grupo("B")
bd_grupoB.cambiar_docente("Mtra. Claudia")

#Resultados

examen = [
    patrones,
    patrones_grupoB,
    patrones_grupoC,
    bd,
    bd_grupoB,
    redes,
    prog,
    calculo,
    fisica,
    ia,
    so
]

for examen in examen:
    print(examen.mostrar())

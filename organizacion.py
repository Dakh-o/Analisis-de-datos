
import pandas as pd
df = pd.read_csv('Actividad_Organizar/datos/datos_rendimiento_universidad.csv')
print("Seleccione con un numero que opcion desea obtener:") # Muestra las primeras filas

print(
    """
    1 Materias con mayor índice de reprobación 
    2 Carreras con mayor promedio 
    3 Tendencias por semestre 
    4 Posibles riesgos académicos""")

opcion = int(input()) 

if opcion == 1:
    print("\n" + "=" * 60)
    print("📊 MATERIAS CON MAYOR ÍNDICE DE REPROBACIÓN")
    print("=" * 60)
    
    # Consideramos reprobado si calificación < 6.0
    reprobados = df[df['calificacion'] < 6.0].groupby('materia').size().sort_values(ascending=False)
    total_por_materia = df.groupby('materia').size()
    
    # Calcular porcentaje de reprobación
    indice_reprobacion = (reprobados / total_por_materia * 100).sort_values(ascending=False)
    
    print("\nTOP 10 MATERIAS CON MAYOR % DE REPROBACIÓN:")
    for i, (materia, porcentaje) in enumerate(indice_reprobacion.head(10).items(), 1):
        print(f"{i:2d}. {materia:<30} {porcentaje:5.1f}% de reprobación")
    
    print(f"\n📌 TOTAL: {len(reprobados)} materias con al menos un reprobado")

elif opcion == 2:
    print("\n" + "=" * 60)
    print("🎓 CARRERAS CON MAYOR PROMEDIO")
    print("=" * 60)
    
    # Promedio por carrera
    carreras_promedio = df.groupby('carrera')['calificacion'].mean().sort_values(ascending=False)
    
    print("\nRANKING DE CARRERAS POR PROMEDIO:")
    for i, (carrera, promedio) in enumerate(carreras_promedio.head(10).items(), 1):
        print(f"{i:2d}. {carrera:<40} {promedio:5.2f} pts")
    
    print(f"\n📌 Promedio general de todas las carreras: {df['calificacion'].mean():.2f}")

elif opcion == 3:
    print("\n" + "=" * 60)
    print("📈 TENDENCIAS POR SEMESTRE")
    print("=" * 60)
    
    # Agrupar por año y semestre
    tendencias = df.groupby(['año', 'semestre'])['calificacion'].agg(['mean', 'count']).round(2)
    
    print("\nEVOLUCIÓN DE CALIFICACIONES POR SEMESTRE:")
    print("Año  Semestre  Promedio  Estudiantes")
    print("-" * 40)
    for (año, semestre), row in tendencias.iterrows():
        print(f"{año}  Semestre {semestre:<2}   {row['mean']:5.2f}    {row['count']:4.0f} estudiantes")    
    # Calcular tendencia (diferencia entre primer y último semestre)
    if len(tendencias) >= 2:
        primer_prom = tendencias.iloc[0]['mean']
        ultimo_prom = tendencias.iloc[-1]['mean']
        diferencia = ultimo_prom - primer_prom
        if diferencia > .2:
            print(f"\n📈 TENDENCIA POSITIVA: +{diferencia:.2f} puntos desde el primer semestre")
        elif diferencia < -0.2:
            print(f"\n📉 TENDENCIA NEGATIVA: {diferencia:.2f} puntos desde el primer semestre")
        else:
            print("\n➡️ SIN CAMBIOS SIGNIFICATIVOS")

elif opcion == 4:
    print("\n" + "=" * 60)
    print("⚠️ POSIBLES RIESGOS ACADÉMICOS")
    print("=" * 60)
    
    # RIESGO 1: Estudiantes con bajo rendimiento (promedio < 6.0)
    # CORREGIDO: usar 'id_estudiante' en lugar de 'id estudiante'
    estudiantes_promedio = df.groupby('id_estudiante')['calificacion'].mean()
    estudiantes_riesgo = estudiantes_promedio[estudiantes_promedio < 6.0].sort_values()
    
    print(f"\n🔴 ESTUDIANTES EN RIESGO (promedio < 6.0): {len(estudiantes_riesgo)}")
    if len(estudiantes_riesgo) > 0:
        print("   Peores 5 promedios:")
        for i, (estudiante, promedio) in enumerate(estudiantes_riesgo.head(5).items(), 1):
            # Buscar la carrera del estudiante
            carrera_est = df[df['id_estudiante'] == estudiante]['carrera'].iloc[0]
            print(f"   {i}. Estudiante {estudiante} - {carrera_est}: {promedio:.2f} pts")
    
    # RIESGO 2: Materias críticas (>30% reprobación)
    reprobados_materia = df[df['calificacion'] < 6.0].groupby('materia').size()
    total_materia = df.groupby('materia').size()
    porcentaje_reprobacion = (reprobados_materia / total_materia * 100).fillna(0)
    materias_criticas = porcentaje_reprobacion[porcentaje_reprobacion > 30].sort_values(ascending=False)
    
    print(f"\n🟠 MATERIAS CRÍTICAS (>30% reprobación): {len(materias_criticas)}")
    if len(materias_criticas) > 0:
        for i, (materia, porcentaje) in enumerate(materias_criticas.head().items(), 1):
            print(f"   {i}. {materia}: {porcentaje:.1f}% reprobación")
    
    # RIESGO 3: Carreras con bajo rendimiento (promedio < 6.5)
    carreras_promedio = df.groupby('carrera')['calificacion'].mean()
    carreras_riesgo = carreras_promedio[carreras_promedio < 6.5].sort_values()
    
    print(f"\n🔵 CARRERAS CON BAJO RENDIMIENTO (promedio < 6.5): {len(carreras_riesgo)}")
    if len(carreras_riesgo) > 0:
        for i, (carrera, promedio) in enumerate(carreras_riesgo.items(), 1):
            print(f"   {i}. {carrera}: {promedio:.2f} pts")
    
    # Resumen ejecutivo
    print("\n" + "-" * 60)
    print("📋 RESUMEN EJECUTIVO DE RIESGOS:")
    print(f"   - Total estudiantes en riesgo (promedio < 6.0): {len(estudiantes_riesgo)}")
    print(f"   - Materias críticas (>30% reprobación): {len(materias_criticas)}")
    print(f"   - Carreras con bajo rendimiento (promedio < 6.5): {len(carreras_riesgo)}")
else:
    print("❌ Opción no válida. Por favor seleccione 1, 2, 3 o 4.")


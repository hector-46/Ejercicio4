import csv

input_file = "Estados.txt"
output_file = "resultado.txt"

estados = []

with open(input_file, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        estados.append({
            "Estado": row["Estado"],
            "Temperatura": int(row["Temperatura"])
        })

# Ordenar por temperatura descendente
estados_ordenados = sorted(estados, key=lambda x: x["Temperatura"], reverse=True)

# Tomar top 10
top_10 = estados_ordenados[:10]

# Guardar resultado
with open(output_file, "w", encoding="utf-8") as f:
    f.write("Top 10 estados con mayor temperatura:\n\n")
    for e in top_10:
        f.write(f"{e['Estado']} - {e['Temperatura']}°C\n")

print("Archivo resultado.txt generado correctamente")
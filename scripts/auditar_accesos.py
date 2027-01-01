import csv
from pathlib import Path

ruta_csv = Path("data/accesos_usuarios.csv")

conflictos_sod = []
cuentas_inactivas = []
riesgos_auditoria = []

with ruta_csv.open(mode="r", encoding="utf-8", newline="") as archivo:
    lector = csv.DictReader(archivo)
    for fila in lector:
        usuario_id = fila["usuario_id"].strip()
        nombre = fila["nombre"].strip()
        area = fila["area"].strip()
        rol = fila["rol"].strip()
        sistema = fila["sistema"].strip()
        crea_mod = fila["acceso_creacion_modificacion"].strip().upper()
        aprueba = fila["acceso_aprobacion_pagos"].strip().upper()
        estado = fila["estado"].strip().upper()

        if crea_mod == "SI" and aprueba == "SI":
            conflictos_sod.append((usuario_id, nombre, sistema, rol))

        if estado.startswith("INACTIVO"):
            cuentas_inactivas.append((usuario_id, nombre, sistema, estado))

        if "AUDITOR" in rol.upper() and crea_mod == "SI":
            riesgos_auditoria.append((usuario_id, nombre, area, sistema, rol))

print("=== RESUMEN DE CONTROL DE ACCESOS (ITGC / SoD) ===")
print(f"Conflictos SoD detectados: {len(conflictos_sod)}")
for u_id, nom, sis, rol in conflictos_sod:
    print(f"  - {u_id} | {nom} | {sis} | {rol}")

print(f"\nCuentas inactivas: {len(cuentas_inactivas)}")
for u_id, nom, sis, est in cuentas_inactivas:
    print(f"  - {u_id} | {nom} | {sis} | {est}")

print(f"\nRiesgos de independencia en auditoría: {len(riesgos_auditoria)}")
for u_id, nom, area, sis, rol in riesgos_auditoria:
    print(f"  - {u_id} | {nom} | {area} | {sis} | {rol}")
# Reporte de Hallazgos y Plan de Remediación — Control de Accesos y SoD

## Resumen ejecutivo
A partir de la revisión de `data/accesos_usuarios.csv` y la ejecución de `sql/deteccion_sod_y_accesos.sql` y `scripts/auditar_accesos.py`, se identificaron **4 hallazgos** en controles generales de TI (`ITGC`) y gestión de accesos (`IAM`): **2 conflictos directos de Segregación de Funciones (SoD)**, **1 cuenta inactiva** y **1 riesgo de independencia** en un rol de auditoría.

## Hallazgos detectados

| ID | Usuario / Perfil | Sistema | Hallazgo | Riesgo asociado | Prioridad |
| :--- | :--- | :--- | :--- | :--- | :--- |
| H-01 | `U002` (Lucia Paredes) | `Core_Financiero` | Acceso simultáneo a creación/modificación y aprobación de pagos | Fraude interno o error operativo no detectado (conflicto SoD) | **Alta** |
| H-02 | `U005` (Andres Cordero) | `ERP_Pagos` | Acceso simultáneo a creación/modificación y aprobación de pagos | Modificación indebida de datos/pagos y aprobación sin doble control | **Alta** |
| H-03 | `U004` (Sofia Viteri) | `Core_Financiero` | Cuenta inactiva (`INACTIVO_90D`, último acceso `2026-08-15`) | Uso indebido de cuenta dormida sin revisión reciente | **Media** |
| H-04 | `U006` (Valeria Ortiz) | `Core_Financiero` | Perfil de Auditoría Interna con permiso de modificación (`SI`) | Compromiso de independencia objetiva y trazabilidad de revisión | **Media-Alta** |

## Plan de remediación recomendado
1. **Segregar permisos incompatibles (`H-01`, `H-02`):** separar creación/modificación de aprobación de pagos; si por continuidad operativa se requiere una excepción temporal, exigir autorización formal y control compensatorio registrado.
2. **Depurar cuentas inactivas (`H-03`):** confirmar vigencia laboral/funcional de `U004`, revocar accesos innecesarios y programar revisiones periódicas de accesos (*User Access Review*).
3. **Ajustar rol de auditoría (`H-04`):** limitar el perfil de Auditoría Interna a consulta/lectura (o entorno de evidencia controlado) para mantener independencia.
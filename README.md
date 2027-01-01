# Laboratorio de Control Interno, ITGC y Auditoría de Accesos (IAM / SoD)

## Escenario de negocio
Caso práctico de revisión de Controles Generales de TI (`ITGC`), gestión de accesos (`IAM`) y Segregación de Funciones (`SoD`) en un entorno financiero simulado, enfocado en prevenir fraudes internos, errores operativos y brechas de control.

## Estructura del repositorio
- `docs/flujo_aprobacion_accesos.md`: flujo de ciclo de vida de accesos y controles de aprobación.
- `data/accesos_usuarios.csv`: matriz simulada de usuarios, roles, sistemas y permisos.
- `sql/deteccion_sod_y_accesos.sql`: consultas para detectar conflictos SoD, cuentas inactivas y riesgos en auditoría.
- `scripts/auditar_accesos.py`: script en Python para automatizar la revisión del CSV y resumir hallazgos.
- `reports/hallazgos_y_remediacion.md`: consolidado de hallazgos, criticidades y plan de acción.

## Hallazgos clave del ejercicio
- **Conflictos SoD (`H-01`, `H-02`):** usuarios con capacidad simultánea de crear/modificar y aprobar pagos.
- **Cuenta inactiva (`H-03`):** cuenta sin actividad en 90 días (`INACTIVO_90D`) pendiente de depuración.
- **Independencia de auditoría (`H-04`):** rol de auditoría con permiso de modificación activo.

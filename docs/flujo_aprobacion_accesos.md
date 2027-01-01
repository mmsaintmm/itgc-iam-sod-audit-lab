# Flujo de Gestión de Accesos y Control Interno (ITGC / IAM)

## 1. Solicitud y justificación
- El líder del área solicitante registra el requerimiento indicando sistema, rol de negocio, justificación operativa y fecha de vigencia (si es temporal).
- Se valida que el rol respete el principio de **mínimo privilegio** y las reglas de **Segregación de Funciones (SoD)**.

## 2. Aprobación y segregación de funciones
- Requiere aprobación formal del responsable del proceso/aplicación y, cuando aplique a perfiles sensibles o financieros, validación de Control Interno / Seguridad.
- Ningún usuario debe acumular funciones incompatibles (por ejemplo, crear/modificar proveedores o pagos y a la vez aprobar pagos) sin control compensatorio documentado.

## 3. Aprovisionamiento y registro
- El equipo de accesos/TI otorga el permiso en el sistema (`Core_Financiero`, `ERP_Pagos`, etc.) y deja trazabilidad del ticket, aprobador y fecha.

## 4. Revisión periódica (User Access Review) y bajas
- **Bajas / cambios de cargo:** revocación inmediata al notificarse salida o cambio de rol.
- **Cuentas inactivas:** detección periódica de cuentas sin uso prolongado (`INACTIVO_90D`) para deshabilitación o revisión.
- **Revisión periódica:** certificación trimestral o semestral de accesos críticos y perfiles privilegiados/auditoría.
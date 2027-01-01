-- 1. Conflictos SoD: usuarios con acceso a creación/modificación Y aprobación de pagos
SELECT
    usuario_id,
    nombre,
    area,
    rol,
    sistema,
    estado
FROM accesos_usuarios
WHERE acceso_creacion_modificacion = 'SI'
  AND acceso_aprobacion_pagos = 'SI';

-- 2. Cuentas inactivas (control de ciclo de vida y depuración)
SELECT
    usuario_id,
    nombre,
    area,
    rol,
    sistema,
    ultimo_acceso,
    estado
FROM accesos_usuarios
WHERE estado LIKE 'INACTIVO%';

-- 3. Riesgo de independencia en perfiles de auditoría con capacidad de modificación
SELECT
    usuario_id,
    nombre,
    area,
    rol,
    sistema,
    acceso_creacion_modificacion,
    estado
FROM accesos_usuarios
WHERE UPPER(rol) LIKE '%AUDITOR%'
  AND acceso_creacion_modificacion = 'SI';
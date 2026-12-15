# coding: utf-8 -*-

equipo = env['equipo.prestamos.equipo']

datos = [
    {'name': 'IMPRESORA INYECCIÓN DE TINTA', 'codigo': 'IMPR01', 'categoria': 'otro', 'estado': 'disponible'},
    {'name': 'IMPRESORA LASER', 'codigo': 'INV02', 'categoria': 'otro', 'estado': 'disponible'},
    {'name': 'Monitor SAMNSUM 55 PULGADAS', 'codigo': 'mon021', 'categoria': 'otro', 'estado': 'disponible'},
    {'name': 'LAPTOP XYZ', 'codigo': 'ABC', 'categoria': 'proyector', 'estado': 'mantenimiento'},
    {'name': 'NUEVA LAPTOP', 'codigo': 'abc1', 'categoria': 'otro', 'estado': 'mantenimiento'},
    {'name': 'MONITOR LG 32 PULGADAS', 'codigo': 'LG01', 'categoria': 'otro', 'estado': 'mantenimiento'},
    {'name': 'MONITOR 24"', 'codigo': 'MON24', 'categoria': 'otro', 'estado': 'mantenimiento'},
    {'name': 'SILLA EJECUTIVA', 'codigo': 'SILLA1', 'categoria': 'otro', 'estado': 'mantenimiento'},
    {'name': 'PC de Escritorio', 'codigo': 'pc011', 'categoria': 'otro', 'estado': 'mantenimiento'},
    {'name': 'Fotocopiadora', 'codigo': 'copy01', 'categoria': 'otro', 'estado': 'mantenimiento'},
]

for d in datos:
    existente = equipo.search([('codigo', '=', d['codigo'])], limit=1)
    if not existente:
        equipo.create(d)

env.cr.commit()
print("Equipos poblados correctamente.")

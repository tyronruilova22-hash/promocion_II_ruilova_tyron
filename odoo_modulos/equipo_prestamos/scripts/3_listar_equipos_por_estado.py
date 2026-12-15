# coding: utf-8 -*-

equipo = env['equipo.prestamos.equipo']
equipos = equipo.search([])
print(len(equipos), "equipos registrados\n")

for estado in ['disponible', 'prestado', 'mantenimiento']:
    filtrados = equipos.filtered(lambda e: e.estado == estado)
    etiqueta = dict(equipo._fields['estado'].selection).get(estado, estado).capitalize()
    print(f"=== {etiqueta} ({len(filtrados)}) ===")
    for eq in filtrados:
        print(f"{eq.codigo:<10} {eq.name}")
    print("===\n")

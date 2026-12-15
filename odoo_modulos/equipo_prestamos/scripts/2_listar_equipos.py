# coding: utf-8 -*-

equipo = env['equipo.prestamos.equipo']
ETIQUETAS=dict(equipo.fields['estado'].selection)

equipos = equipo .search([])

print(f'{len(equipos)} equipos registrados \n')

for estado, etiqueta in ETIQUETAS.items():
    grupo = equipos.filtered(lambda e: e.estado == estado)
    print(f'{etiqueta}: ({len(grupo)})')

    for equipo in grupo:
        print(f' {equipo.codigo or "sin codigo":<12} {equipo.name}')
    print('___===___')
exec)
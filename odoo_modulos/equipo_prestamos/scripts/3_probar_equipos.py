# coding: utf-8 -*-

equipo = env['equipo.prestamos.equipo']
EQUIPOS = [
    {'codigo': 'eq-0101', 'name': 'Laptop Dell Latitude 5440', 'categoria': 'Laptop', 'estado': 'disponible'},
    {'codigo': 'eq-0102', 'name': 'Proyector Epson EB-X41', 'categoria': 'Proyector', 'estado': 'prestado'},
    {'codigo': 'eq-0103', 'name': 'Cámara Canon EOS 90D', 'categoria': 'Cámara', 'estado': 'mantenimiento'},
    {'codigo': 'eq-0104', 'name': 'Laptop HP Spectre x360', 'categoria': 'Laptop', 'estado': 'disponible'},
    {'codigo': 'eq-0105', 'name': 'Proyector BenQ MH535FHD', 'categoria': 'Proyector', 'estado': 'disponible'}
]
creados= 0

for equipos in EQUIPOS:
    if Equipo.search_count([('codigo', '=', equipo['codigo'])]):
        print(f' {equipo.codigo} ya existe, se omite')
        continue
    equipo.create(equipo)
    creados += 1
    print(f' {creados} equipos creados')

env.cr.commit()
total=Equipo.search_count([])
print(f' \n {creados} equipos nuevos. Total en la base de datos: {total}')

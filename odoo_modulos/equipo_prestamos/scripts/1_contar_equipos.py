# coding: utf-8 -*-

equipo = env['equipo.prestamos.equipo']
prestamo = env['equipo.prestamos.prestamo']

print("Equipos :", equipo.search_count([]))
print("Prestamos :", prestamo.search_count([]))
print("Prestamos activos :", prestamo.search_count([('estado', '=', 'activo')]))

# coding: utf-8 -*-
Curso = env['learning.curso']
Leccion = env['learning.leccion']
Estudiante = env['learning.estudiante']

cursos_data = [
    {'name': 'Python Básico', 'codigo': 'PY101', 'precio': 100.0, 'estado': 'publicado'},
    {'name': 'Odoo Developer', 'codigo': 'OD201', 'precio': 250.0, 'estado': 'publicado'},
    {'name': 'Django Avanzado', 'codigo': 'DJ301', 'precio': 180.0, 'estado': 'borrador'},
    {'name': 'Bases de Datos SQL', 'codigo': 'SQL101', 'precio': 120.0, 'estado': 'publicado'},
    {'name': 'JavaScript Moderno', 'codigo': 'JS201', 'precio': 150.0, 'estado': 'finalizado'},
]

cursos_creados = []
for d in cursos_data:
    existente = Curso.search([('codigo', '=', d['codigo'])], limit=1)
    if existente:
        cursos_creados.append(existente)
    else:
        cursos_creados.append(Curso.create(d))

estudiantes_data = [
    {'name': 'Juan Perez', 'email': 'juan@test.com'},
    {'name': 'Maria Lopez', 'email': 'maria@test.com'},
    {'name': 'Carlos Ruiz', 'email': 'carlos@test.com'},
    {'name': 'Ana Torres', 'email': 'ana@test.com'},
    {'name': 'Luis Gomez', 'email': 'luis@test.com'},
]

estudiantes_creados = []
for d in estudiantes_data:
    existente = Estudiante.search([('email', '=', d['email'])], limit=1)
    if existente:
        estudiantes_creados.append(existente)
    else:
        estudiantes_creados.append(Estudiante.create(d))

lecciones_data = [
    {'name': 'Introducción a Python', 'duracion_horas': 2.0, 'curso_id': cursos_creados[0].id},
    {'name': 'Modelos en Odoo', 'duracion_horas': 3.5, 'curso_id': cursos_creados[1].id},
    {'name': 'Vistas XML', 'duracion_horas': 2.5, 'curso_id': cursos_creados[1].id},
    {'name': 'Consultas ORM', 'duracion_horas': 4.0, 'curso_id': cursos_creados[3].id},
    {'name': 'Componentes OWL', 'duracion_horas': 3.0, 'curso_id': cursos_creados[4].id},
]

for d in lecciones_data:
    existente = Leccion.search([('name', '=', d['name'])], limit=1)
    if not existente:
        Leccion.create(d)

cursos_creados[0].estudiante_ids = [(6, 0, [estudiantes_creados[0].id, estudiantes_creados[1].id])]
cursos_creados[1].estudiante_ids = [(6, 0, [estudiantes_creados[1].id, estudiantes_creados[2].id, estudiantes_creados[3].id])]
cursos_creados[3].estudiante_ids = [(6, 0, [estudiantes_creados[0].id, estudiantes_creados[4].id])]

env.cr.commit()
print("Datos demo creados: %d cursos, %d lecciones, %d estudiantes." % (
    len(Curso.search([])), len(Leccion.search([])), len(Estudiante.search([]))
))

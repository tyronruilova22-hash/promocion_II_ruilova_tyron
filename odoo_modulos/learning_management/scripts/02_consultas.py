# coding: utf-8 -*-
"""
02_consultas.py
Resuelve las 20 actividades de la tarea práctica de Odoo Shell
Tema: Learning Management (Cursos, Lecciones, Estudiantes)
"""

Curso = env['learning.curso']
Leccion = env['learning.leccion']
Estudiante = env['learning.estudiante']

# 1. Crear al menos cinco registros en el primer modelo con create()
print("\n=== ACTIVIDAD 1: Crear 5 registros en el primer modelo ===")
cursos = Curso.search([('codigo', 'in', ['PY101','OD201','DJ301','SQL101','JS201'])], order='id asc')
if len(cursos) < 5:
    cursos = [Curso.create({'name': n, 'codigo': c, 'precio': p, 'estado': e}) for n, c, p, e in [
        ('Python Básico','PY101',100.0,'publicado'),
        ('Odoo Developer','OD201',250.0,'publicado'),
        ('Django Avanzado','DJ301',180.0,'borrador'),
        ('Bases de Datos SQL','SQL101',120.0,'publicado'),
        ('JavaScript Moderno','JS201',150.0,'finalizado'),
    ]]
    cursos = Curso.search([('codigo', 'in', ['PY101','OD201','DJ301','SQL101','JS201'])], order='id asc')
print("Cursos creados:", cursos.mapped('name'))

# 2. Crear al menos cinco registros en el segundo modelo con relación al primero
print("\n=== ACTIVIDAD 2: Crear 5 registros en el segundo modelo ===")
lecciones = Leccion.search([('name', 'in', ['Intro a Python','Modelos Odoo','Vistas XML','Consultas ORM','Componentes OWL'])], order='id asc')
if len(lecciones) < 5:
    l1 = Leccion.create({'name': 'Intro a Python', 'duracion_horas': 2.0, 'curso_id': cursos[0].id})
    l2 = Leccion.create({'name': 'Modelos Odoo', 'duracion_horas': 3.5, 'curso_id': cursos[1].id})
    l3 = Leccion.create({'name': 'Vistas XML', 'duracion_horas': 2.5, 'curso_id': cursos[1].id})
    l4 = Leccion.create({'name': 'Consultas ORM', 'duracion_horas': 4.0, 'curso_id': cursos[3].id})
    l5 = Leccion.create({'name': 'Componentes OWL', 'duracion_horas': 3.0, 'curso_id': cursos[4].id})
    lecciones = Leccion.search([('name', 'in', ['Intro a Python','Modelos Odoo','Vistas XML','Consultas ORM','Componentes OWL'])], order='id asc')
print("Lecciones creadas:", lecciones.mapped('name'))
print("Relaciones:", [(l.name, l.curso_id.name) for l in lecciones])

# 3. Consultar todos los registros del primer modelo con search()
print("\n=== ACTIVIDAD 3: search() de todos los cursos ===")
todos = Curso.search([])
print("Todos:", todos)
print("Nombres:", todos.mapped('name'))

# 4. Consultar un registro específico con browse()
print("\n=== ACTIVIDAD 4: browse() de un registro ===")
c1 = Curso.browse([cursos[0].id])
print("Con browse():", c1, "->", c1.name, c1.codigo, c1.precio)

# 5. Consultar con dominio y search()
print("\n=== ACTIVIDAD 5: search() con dominio ===")
publicados = Curso.search([('estado', '=', 'publicado')])
print("Cursos publicados:", publicados.mapped('name'))

# 6. Modificar dos o más campos con write()
print("\n=== ACTIVIDAD 6: write() sobre un registro ===")
c1.write({'name': 'Python Básico Actualizado', 'precio': 110.0})
print("Modificado:", c1.name, "| Precio:", c1.precio)

# 7. Modificar varios registros con search() y write()
print("\n=== ACTIVIDAD 7: search() + write() múltiple ===")
borradores = Curso.search([('estado', '=', 'borrador')])
borradores.write({'precio': 200.0})
print("Actualizados:", borradores.mapped('name'), "->", borradores.mapped('precio'))

# 8. Eliminar un registro con unlink() demostrando que existe antes
print("\n=== ACTIVIDAD 8: unlink() ===")
tmp = Curso.create({'name': 'Temporal', 'codigo': 'TMP01', 'precio': 10.0})
print("Existe antes:", tmp, "|", tmp.name)
tmp.unlink()
print("Búsqueda tras unlink:", Curso.search([('codigo', '=', 'TMP01')]))

# 9. Registros del segundo modelo de un registro específico del primero
print("\n=== ACTIVIDAD 9: Lecciones de un curso específico ===")
lecciones_curso1 = Leccion.search([('curso_id', '=', cursos[0].id)])
print("Curso:", cursos[0].name, "-> Lecciones:", lecciones_curso1.mapped('name'))

# 10. Acceder desde el primer modelo a los registros relacionados
print("\n=== ACTIVIDAD 10: Acceso por campo relacional (One2many) ===")
print("Curso:", cursos[0].name)
print("leccion_ids:", cursos[0].leccion_ids.mapped('name'))

# 11. Operadores lógicos & | !
print("\n=== ACTIVIDAD 11: Operadores lógicos ===")
and_res = Curso.search(['&', ('estado', '=', 'publicado'), ('precio', '>', 120.0)])
print("AND:", and_res.mapped('name'))
or_res = Curso.search(['|', ('estado', '=', 'borrador'), ('estado', '=', 'finalizado')])
print("OR:", or_res.mapped('name'))
not_res = Curso.search(['!', ('estado', '=', 'publicado')])
print("NOT:", not_res.mapped('name'))

# 12. order y limit
print("\n=== ACTIVIDAD 12: order y limit ===")
ordenados = Curso.search([], order='precio desc', limit=3)
print("Top 3 por precio desc:", ordenados.mapped('name'), ordenados.mapped('precio'))

# 13. limit y offset (paginación)
print("\n=== ACTIVIDAD 13: Paginación limit + offset ===")
pagina = Curso.search([], order='name asc', limit=2, offset=2)
print("Página (limit=2, offset=2):", pagina.mapped('name'))

# 14. Campos relacionados: acceder a datos de la relación
print("\n=== ACTIVIDAD 14: Acceso a datos relacionados ===")
for l in lecciones:
    print(l.name, "-> Curso:", l.curso_id.name, "| Código:", l.curso_id.codigo, "| Precio:", l.curso_id.precio)

# 15. search_count()
print("\n=== ACTIVIDAD 15: search_count() ===")
print("Total cursos:", Curso.search_count([]))
print("Total lecciones:", Leccion.search_count([]))
print("Total estudiantes:", Estudiante.search_count([]))

# 16. _read_group() con id:count
print("\n=== ACTIVIDAD 16: _read_group() por estado con id:count ===")
grupo_estado = Curso._read_group(domain=[], groupby=['estado'], aggregates=['id:count'])
print("Cursos por estado:", grupo_estado)

# 17. Sumatoria con sum
print("\n=== ACTIVIDAD 17: Suma de precios (sum) ===")
suma_precios = Curso._read_group(domain=[], groupby=[], aggregates=['precio:sum'])
print("Suma de precios:", suma_precios)

# 18. Promedio con avg
print("\n=== ACTIVIDAD 18: Promedio de precios (avg) ===")
prom_precios = Curso._read_group(domain=[], groupby=[], aggregates=['precio:avg'])
print("Promedio de precios:", prom_precios)

# 19. Mínimo y máximo con min y max
print("\n=== ACTIVIDAD 19: Mínimo y máximo (min, max) ===")
minmax_precios = Curso._read_group(domain=[], groupby=[], aggregates=['precio:min', 'precio:max'])
print("Mín y máx precios:", minmax_precios)

# 20. Consulta combinada: 2+ agregaciones + agrupación
print("\n=== ACTIVIDAD 20: Consulta combinada ===")
combinada = Curso._read_group(
    domain=[],
    groupby=['estado'],
    aggregates=['precio:sum', 'precio:avg', 'id:count'],
)
print("Combinada por estado:", combinada)
print("Interpretación: por cada estado se muestra la cantidad de cursos, la suma de precios y el promedio de precios.")



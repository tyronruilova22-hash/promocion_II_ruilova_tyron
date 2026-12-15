Consultar etiquetas

>>> Etiqueta = env['equipo.prestamos.etiqueta']
>>> etiquetas = Etiqueta.search([])
>>> etiquetas

>>> etiquetas.ids
[1, 3, 2]

>>> etiquetas.mapped('name')
['Clases', 'Esson', 'Navidad']


Consultar equipos

>>> Equipo = env['equipo.prestamos.equipo']
>>> equipos = Equipo.search([])
>>> equipos
equipo.prestamos.equipo(3, 1, 2)

Tamaño de un arreglo (len)

>>> len(prestamos)

>>> len(equipos)
3

Filtrar registros (filtered)

>>> equipos.filtered(lambda e: e.estado == 'disponible')
equipo.prestamos.equipo(2,)

Ordenar registros (sorted)

>>> equipos.sorted('name', reverse=True)
equipo.prestamos.equipo(2, 1, 3)

>>> equipos.sorted(key=lambda e: (e.categoria, e.name))
equipo.prestamos.equipo(3, 2, 1)

Borrar caché de Shell

>>> env.cr.rollback()
>>> env.invalidate_all()

# Luego volver a montar los modelos y consultar en la base de datos.

Recorrer un recordset

>>> Equipo = env['equipo.prestamos.equipo']
>>> equipos = Equipo.search([])

>>> for equipo in equipos:
...     print("Nombre del equipo: " + equipo.name)
...     if equipo.marca_id:
...         print("Marca: " + equipo.marca_id.name)
...

Recorrer préstamos

>>> for prestamo in env['equipo.prestamos.prestamo'].browse(self.ids):
...     print('Prestamo equipo ' + prestamo.equipo_id.name)
...

Consultar usuario actual

>>> env.user.name
'OdooBot'

teoria de conjunto

>>> a = Equipo.browse([1,2,3])
>>> b = Equipo.browse([2,3,4])
>>> a | b #Union
equipo.prestamos.equipo(1, 2, 3, 4)

>>> a & b # Interseccion
equipo.prestamos.equipo(2, 3)

>>> a - b # Diferencia
equipo.prestamos.equipo(1,)

contexto usuario
>>> env.user.name
'OdooBot'

# Consulta de grupos de usuarios
>>> env.ref('base.group_user')
res.groups(1,)

# Consulta d eocntexto
>>> env.context
{'lang': 'en_US', 'tz': 'Europe/Brussels', 'uid': 1}

sudo - privilegios elevados
env['equipo.prestamos.prestamo'].sudo().search_count([])
1

#Comsultas simploe y multiples

>>> Equipo.search([('estado', '=', 'disponible')])
equipo.prestamos.equipo(4, 2)

>>> Equipo.search([('estado', '=', 'disponible'), ('name', '=', 'ASUS')])



>>> for equipo in equipos:
...     print("Equipo nombre:", equipo.name)
...     print("Equipo codigo:", equipo.codigo)
... 
Equipo nombre: ASUS
Equipo codigo: ABC-3
Equipo nombre: IMPRESORA LASER
Equipo codigo: SD-4586
Equipo nombre: LAPTOP XYZ
Equipo codigo: ABC
Equipo nombre: MONITOR 24
Equipo codigo: KR-4526
Equipo nombre: NUEVA LAPTOP
Equipo codigo: ABC1

>>> for equipo in Equipo.search([], order='name', limit='4', offset=0):
...     print('Nombre equipo :', equipo.name)
... 
Nombre equipo : ASUS
Nombre equipo : IMPRESORA LASER
Nombre equipo : LAPTOP XYZ
Nombre equipo : MONITOR 24

>>> contar_equipos = Equipo.search_count([])
>>> print("canridad equipos", contar_equipos)
canridad equipos 5

>>> cantidad_equipo_disponible = Equipo.search([('estado', '=', 'disponible')])
>>> print("cantidad de equipos disponibles:", cantidad_equipo_disponible)
cantidad de equipos disponibles: equipo.prestamos.equipo(4, 2)

>>> cantidad_equipo_mantenimiento = Equipo.search([('estado', '=', 'mantenimiento')])
>>> print("cantidad de equipos en mantenimiento:", cantidad_equipo_mantenimiento)
cantidad de equipos en mantenimiento: equipo.prestamos.equipo(1,)

dominio de rango
# SEr diferente

>>> Equipo.search([('estado', '!=', 'disponible')])
equipo.prestamos.equipo(3, 1, 5)

>>> equipos = Equipo.search([('estado', 'in', ['disponible', 'mantenimiento'])])>>> equipos
equipo.prestamos.equipo(4, 1, 2)
>>> equipos = Equipo.search_count([('estado', 'in', ['disponible', 'mantenimiento'])])
>>> equipos
3

>>> equipos = Equipo.search_count([('name', 'like', 'MONI')])
>>> equipos
1


>>> equipos = Equipo.search_count([('name', 'ilike', 'MONI')])
>>> equipos
1

>>> equipos = Equipo.search_count([('name', 'like', 'moni')])
>>> equipos
0

>>> equipos = Equipo.search([('name', 'not in', ['disponible', 'manteimiento'])])
>>> equipos
equipo.prestamos.equipo(3, 4, 1, 5, 2)

los demas not de lo de arriba

>>> equipo=Equipo.search_count([('id', '>=', '3')])
>>> equipo
3
>>> equipo=Equipo.search_count([('id', '=', '3')])
>>> equipo
1
>>> equipo=Equipo.search_count([('id', '>', '3')])
>>> equipo
2
>>> equipo=Equipo.search_count([('id', '<=', '3')])
>>> equipo
3
>>> equipo=Equipo.search_count([('id', '<', '3')])
>>> equipo
2

>>> equipos=Equipo.search(['|', ('estado', '=', 'disponible'), ('categoria', '=', 'impresora')])
>>> equipos
equipo.prestamos.equipo(3, 4, 2)

>>> equipos=Equipo.search([('estado', '=', 'disponible'), '|', ('estado', '=', 'disponible'), ('categoria', '=', 'impresora')])
>>> equipos
equipo.prestamos.equipo(4, 2)

filtro[]

def dominio_equipos(categoria=None, solo_disponible=False):
    filtro = []
    if categoria:
        filtro.append(('categoria', '=', categoria))
    if solo_disponible:
        filtro.append(('estado', '=', 'disponible'))
    return env['equipo.prestamos.equipo'].search(filtro)


##
__________________________________________________________________
# 1. Instancia de modelos
Etiqueta = env['equipo.prestamos.etiqueta']
Equipo = env['equipo.prestamos.equipo']
Prestamo = env['equipo.prestamos.prestamo']

# 2. Consultas de Etiquetas (Many2many)
etiquetas = Etiqueta.search([])
print("Etiquetas:", etiquetas.mapped('name'))

# 3. Pruebas de búsqueda y paginación (Equipos)
equipos = Equipo.search([('estado', '=', 'disponible')])
print("Equipos disponibles:", equipos.mapped('name'))

equipos_ordenados = Equipo.search([], order='name desc', limit=2, offset=0)
print("2 primeros equipos ordenados:", equipos_ordenados.mapped('name'))

# 4. Uso de search_count
contar_equipos = Equipo.search_count([])
print("Cantidad total de equipos:", contar_equipos)

contar_disponibles = Equipo.search_count([('estado', '=', 'disponible')])
print("Cantidad de equipos disponibles:", contar_disponibles)

# 5. Contexto y permisos (sudo)
print("Contexto actual:", env.context)
cantidad_prestamos_sudo = Prestamo.sudo().search_count([])
print("Préstamos (con sudo):", cantidad_prestamos_sudo)

# 6. Bucle for final
for equipo in Equipo.search([], order='name desc', limit=4, offset=0):
    print("nombre equipo :", equipo.name)

# 7. Operadores numéricos en dominios
print("Equipos ID > 3:", Equipo.search_count([('id', '>', 3)]))
print("Equipos ID <= 3:", Equipo.search_count([('id', '<=', 3)]))
print("Equipos ID < 3:", Equipo.search_count([('id', '<', 3)]))

# 8. Operador 'in' (dentro de)
print("Equipos ID en 'c' (3):", Equipo.search_count([('id', 'in', 'c')]))

# 9. Operador AND (Equipos Disponibles Y de categoría Proyector)
# Nota: En Odoo las comas en una lista actúan como AND por defecto
equipos_and = Equipo.search([('estado', '=', 'disponible'), ('categoria', '=', 'proyector')])
print("Equipos Disponibles y Proyector:", equipos_and.mapped('name'))

# 10. Operador AND explícito (&)
equipos_and_explicito = Equipo.search(['&', ('estado', '=', 'disponible'), ('categoria', '=', 'proyector')])
print("Equipos AND explícito:", equipos_and_explicito.mapped('name'))

# 11. Operador OR explícito (|)
equipos_or = Equipo.search(['|', ('estado', '=', 'disponible'), ('categoria', '=', 'proyector')])
print("Equipos OR:", equipos_or.mapped('name'))

Prestamo = env['equipo.prestamos.prestamo']

print("Suma días atraso:", Prestamo._read_group(domain=[], groupby=[], aggregates=['dias_atraso:sum']))
print("Promedio días atraso:", Prestamo._read_group(domain=[], groupby=[], aggregates=['dias_atraso:avg']))
print("Mínimo días atraso:", Prestamo._read_group(domain=[], groupby=[], aggregates=['dias_atraso:min']))
print("Máximo días atraso:", Prestamo._read_group(domain=[], groupby=[], aggregates=['dias_atraso:max']))
print("Conteo de préstamos:", Prestamo._read_group(domain=[], groupby=[], aggregates=['id:count']))



###3









































































































def domini_equipos(self, categoria=None, solo_disponibles=False):
    dominio = []
    if solo_disponibles:
        dominio.append(('estado', '=', 'disponible '))
    if categoria:
        dominio.append(('categoria', '=', categoria))
    return self.env['equipo.prestamos.equipo'].search(dominio)

    
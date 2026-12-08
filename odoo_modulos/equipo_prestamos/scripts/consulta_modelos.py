#Instancia de modelo
Etiqueta = env['equipo.prestamos.etiqueta']
#recuperar datos de la base de datos
etiquetas = Etiqueta.search([])

#imprimir ids
print("=== TODAS LAS ETIQUETAS ===")
print(etiquetas)

print("\n=== IDs DE LAS ETIQUETAS ===")
print(etiquetas.ids)

print("\n=== NOMBRES DE LAS ETIQUETAS ===")
print(etiquetas.mapped('name'))

print("\n=== TAMAÑO DEL ARREGLO ===")
print(len(etiquetas))

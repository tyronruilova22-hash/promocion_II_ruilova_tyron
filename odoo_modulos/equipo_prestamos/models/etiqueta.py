from odoo import models, fields

class Etiqueta(models.Model):
    _name = 'equipo.prestamos.etiqueta'
    _description = 'Etiquetas para los equipos'

    name = fields.Char(string='Nombre', required=True)
    color = fields.Integer(string='Color')

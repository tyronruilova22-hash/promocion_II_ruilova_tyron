from odoo import models, fields

class Prestamo(models.Model):
    _name = 'equipo.prestamos.prestamo'
    _description = 'Registro de préstamos'

    name = fields.Char(string='Referencia', required=True)
    equipo_id = fields.Many2one('equipo.prestamos.equipo', string='Equipo')
    fecha_prestamo = fields.Date(string='Fecha de préstamo')

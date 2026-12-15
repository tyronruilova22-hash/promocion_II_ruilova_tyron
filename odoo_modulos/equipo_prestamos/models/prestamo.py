from odoo import models, fields

class Prestamo(models.Model):
    _name = 'equipo.prestamos.prestamo'
    _description = 'Registro de préstamos'

    name = fields.Char(string='Referencia', required=True)
    equipo_id = fields.Many2one('equipo.prestamos.equipo', string='Equipo')
    solicitante_id = fields.Many2one('res.partner', string='Solicitante')
    fecha_prestamo = fields.Date(string='Fecha de préstamo')
    estado = fields.Selection([
        ('prestado', 'Prestado'),
        ('devuelto', 'Devuelto'),
        ('retrasado', 'Retrasado'),
    ], string='Estado', default='prestado')
    dias_atraso = fields.Integer(string='Días de atraso', default=0)
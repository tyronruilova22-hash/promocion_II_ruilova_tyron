from odoo import models, fields

class Leccion(models.Model):
    _name = 'learning.leccion'
    _description = 'Lecciones del Curso'
    _order = 'sequence asc'

    name = fields.Char(string='Título de la Lección', required=True)
    sequence = fields.Integer(string='Secuencia', default=10)
    duracion_horas = fields.Float(string='Duración (Horas)')
    curso_id = fields.Many2one('learning.curso', string='Curso', required=True, ondelete='cascade')

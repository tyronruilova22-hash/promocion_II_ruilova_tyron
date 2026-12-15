from odoo import models, fields

class Estudiante(models.Model):
    _name = 'learning.estudiante'
    _description = 'Estudiantes del sistema'

    name = fields.Char(string='Nombre Completo', required=True)
    email = fields.Char(string='Correo Electrónico')
    
    # Relación Muchos a Muchos inversa (opcional, pero útil)
    curso_ids = fields.Many2many('learning.curso', string='Cursos Inscritos')

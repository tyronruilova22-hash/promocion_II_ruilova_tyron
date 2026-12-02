from odoo import models, fields, api

class Curso(models.Model):
    _name = 'learning.curso'
    _description = 'Gestión de Cursos'
    _order = 'name asc'

    name = fields.Char(string='Nombre del Curso', required=True)
    codigo = fields.Char(string='Código', required=True, unique=True)
    instructor_id = fields.Many2one('res.users', string='Instructor Asignado')
    descripcion = fields.Text(string='Descripción del Curso')
    precio = fields.Float(string='Precio de Matrícula')
    estado = fields.Selection([
        ('borrador', 'Borrador'),
        ('publicado', 'Publicado'),
        ('finalizado', 'Finalizado')
    ], string='Estado', default='borrador')
    
    leccion_ids = fields.One2many('learning.leccion', 'curso_id', string='Lecciones')
    total_lecciones = fields.Integer(string='Total Lecciones', compute='_compute_total_lecciones')

    @api.depends('leccion_ids')
    def _compute_total_lecciones(self):
        for record in self:
            record.total_lecciones = len(record.leccion_ids)

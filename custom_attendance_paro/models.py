from odoo import fields, models


class ParoTecnicoReporte(models.Model):
    _name = 'paro.tecnico.reporte'
    _description = 'Reporte de paro técnico'
    _order = 'fecha_hora desc'
    _rec_name = 'employee_id'

    employee_id = fields.Many2one('hr.employee', 'Empleado', required=True, readonly=True)
    company_id = fields.Many2one(related='employee_id.company_id', store=True)
    fecha = fields.Date('Día', required=True, readonly=True)
    fecha_hora = fields.Datetime('Fecha y hora', required=True, readonly=True)

    _un_reporte_por_dia = models.Constraint(
        'unique(employee_id, fecha)', 'El empleado ya se reportó ese día.')

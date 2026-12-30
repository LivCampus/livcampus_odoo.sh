from odoo import fields, http
from odoo.http import request
from odoo.addons.hr_attendance.controllers.main import HrAttendance


class ParoTecnico(http.Controller):

    @http.route('/paro_tecnico/reportar', type='jsonrpc', auth='public')
    def reportar(self, token, employee_id=False, pin_code=False, barcode=False):
        company = HrAttendance._get_company(token)
        if not company:
            return {'ok': False}
        Employee = request.env['hr.employee'].sudo()
        if barcode:
            employee = Employee.search([('barcode', '=', barcode), ('company_id', '=', company.id)], limit=1)
        else:
            employee = Employee.browse(employee_id).exists()
            if employee.company_id != company or (company.attendance_kiosk_use_pin and employee.pin != pin_code):
                employee = Employee
        if not employee:
            return {'ok': False}
        Reporte = request.env['paro.tecnico.reporte'].sudo()
        now = fields.Datetime.now()
        today = fields.Date.context_today(Reporte.with_context(tz=employee.tz))
        if not Reporte.search_count([('employee_id', '=', employee.id), ('fecha', '=', today)]):
            Reporte.create({'employee_id': employee.id, 'fecha': today, 'fecha_hora': now})
        return {'ok': True, 'name': employee.name}

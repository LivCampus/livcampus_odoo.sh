{
    'name': 'Custom Attendance Paro',
    'version': '19.0.1.0.0',
    'summary': 'Reporte de paro técnico desde el kiosco de Asistencias.',
    'category': 'Human Resources/Attendances',
    'author': 'Grupo Sachman',
    'depends': ['hr_attendance'],
    'data': [
        'security/ir.model.access.csv',
        'views/attendance_paro_views.xml',
    ],
    'assets': {
        'hr_attendance.assets_public_attendance': [
            'custom_attendance_paro/static/src/*',
        ],
    },
    'license': 'OPL-1',
    'installable': True,
    'application': False,
}

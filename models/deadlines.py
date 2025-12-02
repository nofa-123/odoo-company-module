from odoo import api, fields, models


class deadline(models.Model):
    _name = "hp.deadline"
    _description = "deadline"
    _log_access = False

    deadline = fields.Text(string='ساعات العمل للشركة ')
    time = fields.Float(string='متوسط ساعات العمل ')
    type = fields.Selection([('room', 'طبيب'), ('sweet', 'موظف اداري'),
                             ('sweet2', 'ممرض')], string='الفئة')
    operation_id = fields.Many2one('hospital.operation', string='الأقسام')
    doctor_pre = fields.Many2one('hospital.doctors', string='الطبيب المحرر للوصفة', ondelete='cascade')

    @api.model
    def name_create(self, name):
        return self.create({'medicine_name': name}).name_get()[0]


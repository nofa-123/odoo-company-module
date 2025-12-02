from odoo import api, fields, models,_



class hospitalDoctor(models.Model):
    _name = "hospital.doctors"
    _description = "hospitalDoctor"
    _log_access = False
    _order = 'sequence,id'

    doctor_name = fields.Char(string='إسم الطبيب')
    education = fields.Char(string='التعليم')
    ref = fields.Char(string='Reference')
    serve = fields.Selection([('yes', 'نعم'), ('no', 'لا')], string='خدمة الاستشارة')
    lab_ids = fields.One2many("hp.lab", "doctor_pre", string="Lab")
    doctor_id = fields.Char(string='هوية الطبيب')
    operation_id = fields.Many2one('hospital.operation', string='الأقسام')
    appointment_count = fields.Integer(string='Appointment Count', compute='_compute_appointment_count', store=True)
    lab_count = fields.Integer(string='Lab Count', compute='_compute_lab_count', store=True)
    appointment_ids = fields.One2many("hospital.appointment", "doc_id", string="Appointments")
    phone = fields.Char(string='Phone')
    email = fields.Char(string='Email')
    address = fields.Char(string='address')
    address_two = fields.Char(string='address')
    image = fields.Image(string='Image')
    stamp = fields.Image(string='التوقيع')
    sequence = fields.Integer(string='Sequence', default=10)

    @api.model
    def name_create(self, name):
        return self.create({'doctor_name': name}).name_get()[0]

    @api.depends('appointment_ids')
    def _compute_appointment_count(self):
        appointment_group = self.env['hospital.appointment'].read_group(domain=[], fields=['doc_id'],
                                                                        groupby=['doc_id'])
        for appointment in appointment_group:
            doc_id = appointment.get('doc_id')[0]
            patient_rec = self.browse(doc_id)
            patient_rec.lab_count = appointment['doc_id_count']
            self -= patient_rec
        self.appointment_count = 0

    def action_view_appointments(self):
        return {
            'name': _('Appointment'),
            'res_model': 'hospital.appointment',
            'view_mode': 'list,form,calendar,activity',
            'target': 'current',
            'context': {'default_doc_id': self.id},
            'domain': [('doc_id', '=', self.id)],
            'type': 'ir.actions.act_window',
        }

    @api.depends('lab_ids')
    def _compute_lab_count(self):
        lab_group = self.env['hp.lab'].read_group(domain=[], fields=['doctor_pre'],
                                                                        groupby=['doctor_pre'])
        for lab in lab_group:
            doc_id = lab.get('doc_id')[0]
            lab_rec = self.browse(doc_id)
            lab_rec.lab_count = lab['doc_id_count']
            self -= lab_rec
        self.lab_count = 0

    def action_view_lab(self):
        return {
            'name': _('Lab'),
            'res_model': 'hp.lab',
            'view_mode': 'list,form,calendar,activity',
            'target': 'current',
            'context': {'default_doctor_pre': self.id},
            'domain': [('doctor_pre', '=', self.id)],
            'type': 'ir.actions.act_window',
        }



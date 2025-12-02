from odoo import api, fields, models



class DoctorOne(models.Model):
    _name = "hospital.doctor.one"
    _description = "doctorOne"
    _order = 'sequence,id'

    doctor_name = fields.Char(string='الطبيب')
    hospital_name = fields.Char(string='Hospital Name')
    sequence = fields.Integer(string='Sequence', default=10)

    @api.model
    def name_create(self, name):
        return self.create({'doctor_name': name}).name_get()[0]


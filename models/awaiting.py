from odoo import api, fields, models



class waiting(models.Model):
    _name = "hospital.waiting"
    _description = "waiting"

    cust_name = fields.Text(string='الاسم')
    cust_code = fields.Char(string='كود المريض')
    patient_id = fields.Many2one('hospital.patient', string='المريض', ondelete='cascade')
    doctor_pre = fields.Many2one('hospital.doctors', string='الطبيب ', ondelete='cascade')
    image = fields.Image(related='patient_id.image', string='Image')


    @api.model
    def name_create(self, name):
        return self.create({'cust_name': name}).name_get()[0]


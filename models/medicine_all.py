from odoo import api, fields, models


class medicine(models.Model):
    _name = "all.medicine"
    _description = "medicine"
    _log_access = False

    personal_id = fields.Many2one('hospital.patient', string='إسم المريض')
    doctor_pre = fields.Many2one('hospital.doctors', string='الطبيب المحرر للوصفة', ondelete='cascade')
    doctor_delivery = fields.Many2one('hospital.doctor.one', string='الطبيب المحول', ondelete='cascade')
    disease = fields.Many2one('record.disease', string=' المرض', ondelete='cascade')
    age_of_diagnoses = fields.Integer(string='العمر عند التشخيص')
    date_of_diagnoses = fields.Integer(string='تاريخ  التشخيص')
    operation_id = fields.Many2one('hospital.operation', string='الأقسام')
    medicine_id = fields.One2many('hp.medicine', 'medicine_name', string='العلاج')
    note = fields.Text(string='ملاحظات الوصفة الطبية')
    patient_state = fields.Selection([('one', 'سيئة'), ('two', 'متوسطه'),
                                      ('three', 'شفي')], string='حالة المريض')
    degree_state = fields.Selection([('one', 'في مرحلة الاخيرة'), ('two', 'متوسط الحدة '),
                                     ('three', 'لايوجد نهائي')], string='حدة المرض')
    date_of_well = fields.Date(string='تاريخ  الشفاء')
    disease_infection = fields.Boolean(string="الامراض المعدية", default=False, copy=False)
    disease_allergies = fields.Boolean(string="أمراض الحساسية", default=False, copy=False)
    lactation = fields.Boolean(string="الرضاعة", default=False, copy=False)
    bearing = fields.Boolean(string="تحزير الحمل", default=False, copy=False)

    @api.model
    def name_create(self, name):
        return self.create({'date_of_diagnoses': name}).name_get()[0]


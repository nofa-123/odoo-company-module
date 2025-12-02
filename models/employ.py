from odoo import api, fields, models



class hospitalDepartment(models.Model):
    _name = "hospital.depart"
    _description = "hospitalDepartment"
    _log_access = False

    doctor_name = fields.Char(string='إسم الموظف')
    education = fields.Char(string='المنصب الوظيفي')
    phone = fields.Char(string='الهاتف المحمول ')
    phone1 = fields.Char(string='هاتف العمل ')
    email = fields.Char(string='البريد الاكتروني')
    location = fields.Char(string='مكان العمل ')
    image = fields.Image(string='Image')
    department = fields.Char(string=' القسم ')
    department1 = fields.Char(string=' المنصب الوظيفي ')
    department2 = fields.Char(string=' المدير ')
    address = fields.Char(string=' عنوان العمل ')
    boss = fields.Char(string='المدرب')
    work_hour = fields.Char(string='ساعات العمل')
    emp_id = fields.Char(string='الرقم القومي ')
    emp_pass = fields.Char(string='رقم جواز السفر ')
    emp_bank = fields.Char(string='رقم الحساب البنكي ')
    gender = fields.Selection([('male', 'ذكر'), ('female', 'أنثي')], string='الجنس', default='female')
    date_of_birth = fields.Date(string='تاريخ الميلاد')
    city_of_birth = fields.Date(string='مكان الميلاد')
    cont_of_birth = fields.Date(string='يلد الميلاد')
    child = fields.Integer(string='عدد الابناء')
    nub = fields.Integer(string='رقم التاشيرة')
    nub2 = fields.Integer(string='رقم تصريح العمل')
    call = fields.Integer(string='رقم جهه اتصال للطواري')
    person = fields.Integer(string=' جهه اتصال للطواري')
    single = fields.Selection([('single', 'اعزب'), ('maried', 'متزوج')], string='الحالة الاجتماعية', default='single')

    @api.model
    def name_create(self, name):
        return self.create({'doctor_name': name}).name_get()[0]


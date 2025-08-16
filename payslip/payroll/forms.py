from django import forms

TEMPLATE_CHOICES = [
    ("classic", "Classic"),
    ("modern", "Modern"),
    ("clean", "Clean Minimal"),
]

class PayslipForm(forms.Form):
    # Company
    company_name = forms.CharField(max_length=120)
    company_address = forms.CharField(widget=forms.Textarea, required=False)

    # Employee
    employee_name = forms.CharField(max_length=120)
    employee_id = forms.CharField(max_length=40)
    designation = forms.CharField(max_length=120, required=False)
    department = forms.CharField(max_length=120, required=False)
    bank_account = forms.CharField(max_length=40, required=False)
    ifsc = forms.CharField(max_length=15, required=False)
    pan = forms.CharField(max_length=15, required=False)
    uan = forms.CharField(max_length=20, required=False)

    # Period
    month = forms.CharField(max_length=20)
    year = forms.IntegerField()
    pay_date = forms.DateField(input_formats=["%Y-%m-%d"])

    # Earnings
    basic = forms.DecimalField(max_digits=10, decimal_places=2, initial=0)
    hra = forms.DecimalField(max_digits=10, decimal_places=2, initial=0)
    allowances = forms.DecimalField(max_digits=10, decimal_places=2, initial=0)
    bonus = forms.DecimalField(max_digits=10, decimal_places=2, initial=0)

    # Deductions
    pf = forms.DecimalField(max_digits=10, decimal_places=2, initial=0)
    esi = forms.DecimalField(max_digits=10, decimal_places=2, initial=0)
    professional_tax = forms.DecimalField(max_digits=10, decimal_places=2, initial=0)
    tds = forms.DecimalField(max_digits=10, decimal_places=2, initial=0)
    other_deductions = forms.DecimalField(max_digits=10, decimal_places=2, initial=0)

    # Template & Notes
    template = forms.ChoiceField(choices=TEMPLATE_CHOICES, initial="modern")
    notes = forms.CharField(widget=forms.Textarea, required=False)

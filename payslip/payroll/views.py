from django.shortcuts import render
from django.http import HttpResponseBadRequest
from django.utils import timezone
from .forms import PayslipForm
from .utils import render_pdf

# Mapping from form choice value → actual HTML file
TEMPLATE_MAP = {
    "classic": "payroll/classic.html",
    "modern": "payroll/modern.html",
    "clean": "payroll/clean.html",
}

def home(request):
    form = PayslipForm(initial={
        "company_name": "",
        "company_address":"" ,
        "month": timezone.localdate().strftime("%B"),
        "year": timezone.localdate().year,
        "pay_date": timezone.localdate().strftime("%Y-%m-%d"),
        "basic": 0, "hra": 0, "allowances": 0, "bonus": 0,
        "pf": 0, "esi": 0, "professional_tax": 200, "tds": 0, "other_deductions": 0,
    })
    return render(request, "payroll/form.html", {"form": form})

def preview(request):
    if request.method != "POST":
        return HttpResponseBadRequest("Invalid request")

    form = PayslipForm(request.POST)
    if not form.is_valid():
        return render(request, "payroll/form.html", {"form": form})

    d = form.cleaned_data
    totals = _totals(d)

    # Map template choice to file
    selected_template = d.get("template", "modern")
    template_name = TEMPLATE_MAP.get(selected_template, "payroll/modern.html")

    # NEW: build lists for {% for %}
    earnings_list = [
        {"label": "Basic", "amount": d["basic"]},
        {"label": "HRA", "amount": d["hra"]},
        {"label": "Allowances", "amount": d["allowances"]},
        {"label": "Bonus", "amount": d["bonus"]},
    ]
    deductions_list = [
        {"label": "PF", "amount": d["pf"]},
        {"label": "ESI", "amount": d["esi"]},
        {"label": "Professional Tax", "amount": d["professional_tax"]},
        {"label": "TDS", "amount": d["tds"]},
        {"label": "Other", "amount": d["other_deductions"]},
    ]

    return render(request, template_name, {
        "d": d,
        "totals": totals,
        "pdf": False,
        "earnings_list": earnings_list,
        "deductions_list": deductions_list
    })

def download(request):
    if request.method != "POST":
        return HttpResponseBadRequest("Invalid request")

    form = PayslipForm(request.POST)
    if not form.is_valid():
        return render(request, "payroll/form.html", {"form": form})

    d = form.cleaned_data
    totals = _totals(d)

    # Use the same template for download as in preview
    selected_template = d.get("template", "modern")
    template_name = TEMPLATE_MAP.get(selected_template, "payroll/modern.html")

    # NEW: build lists for {% for %}
    earnings_list = [
        {"label": "Basic", "amount": d["basic"]},
        {"label": "HRA", "amount": d["hra"]},
        {"label": "Allowances", "amount": d["allowances"]},
        {"label": "Bonus", "amount": d["bonus"]},
    ]
    deductions_list = [
        {"label": "PF", "amount": d["pf"]},
        {"label": "ESI", "amount": d["esi"]},
        {"label": "Professional Tax", "amount": d["professional_tax"]},
        {"label": "TDS", "amount": d["tds"]},
        {"label": "Other", "amount": d["other_deductions"]},
    ]

    filename = f"Payslip_{d['employee_id']}_{d['month']}_{d['year']}.pdf"

    return render_pdf(template_name, {
        "d": d,
        "totals": totals,
        "pdf": True,
        "earnings_list": earnings_list,
        "deductions_list": deductions_list
    }, filename=filename, download=True)

def _totals(d):
    earnings = float(d.get("basic", 0)) + float(d.get("hra", 0)) + float(d.get("allowances", 0)) + float(d.get("bonus", 0))
    deductions = float(d.get("pf", 0)) + float(d.get("esi", 0)) + float(d.get("professional_tax", 0)) + float(d.get("tds", 0)) + float(d.get("other_deductions", 0))
    return {
        "earnings": round(earnings, 2),
        "deductions": round(deductions, 2),
        "net": round(earnings - deductions, 2)
    }

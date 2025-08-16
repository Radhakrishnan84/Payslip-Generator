import io
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa

def render_pdf(template_name, context, filename="payslip.pdf", download=True):
    """
    Render a PDF using xhtml2pdf with inline styles so it matches the preview.
    """
    template = get_template(template_name)
    html = template.render(context)  # render template with context

    buffer = io.BytesIO()
    pdf = pisa.CreatePDF(src=html, dest=buffer, encoding='utf-8')
    if pdf.err:
        return HttpResponse("Error generating PDF", status=500)

    resp = HttpResponse(buffer.getvalue(), content_type='application/pdf')
    disposition = "attachment" if download else "inline"
    resp["Content-Disposition"] = f'{disposition}; filename="{filename}"'
    return resp


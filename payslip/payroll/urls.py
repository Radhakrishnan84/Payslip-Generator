from django.urls import path
from . import views

app_name = "payroll"

urlpatterns = [
    path("", views.home, name="home"),
    path("preview/", views.preview, name="preview"),
    path("download/", views.download, name="download"),
]

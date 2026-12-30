import os
from django.conf import settings
from django.core.wsgi import get_wsgi_application
from django.http import JsonResponse
from django.urls import path

if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY="dummy-secret-key-untuk-belajar",
        ALLOWED_HOSTS=["*"],
        ROOT_URLCONF=__name__,
    )


def home(request):
    return JsonResponse({
        "status": "ok",
        "message": "API Django dummy berjalan di Docker VPS!",
    })


def list_mahasiswa(request):
    data = [
        {"nim": "A11.2024.001", "nama": "Budi Santoso", "prodi": "Teknik Informatika"},
        {"nim": "A11.2024.002", "nama": "Siti Aminah", "prodi": "Sistem Informasi"},
    ]
    return JsonResponse({"total": len(data), "data": data})


urlpatterns = [
    path("", home),
    path("api/mahasiswa/", list_mahasiswa),
]

application = get_wsgi_application()

if __name__ == "__main__":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", __name__)
    from django.core.management import execute_from_command_line
    execute_from_command_line(["manage.py", "runserver", "0.0.0.0:8000"])

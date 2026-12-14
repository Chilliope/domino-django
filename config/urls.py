"""
URL configuration for the Domino Django project.

The root route is a lightweight startup check. Feature routes can be
included here when the game application is introduced.
"""

from django.contrib import admin
from django.http import HttpResponse
from django.urls import path


def home(request):
    return HttpResponse(
        """
        <!doctype html>
        <html lang="id">
        <head>
            <meta charset="utf-8">
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <title>Domino Django</title>
            <style>
                body { font-family: system-ui, sans-serif; max-width: 720px;
                       margin: 12vh auto; padding: 0 24px; line-height: 1.6; }
                h1 { margin-bottom: 8px; }
                .status { display: inline-block; padding: 4px 10px;
                          border-radius: 999px; background: #e8f5e9; color: #216e39; }
            </style>
        </head>
        <body>
            <p class="status">Django is running</p>
            <h1>Domino Django</h1>
            <p>Startup project berhasil dijalankan. Fondasi aplikasi siap
               dikembangkan secara bertahap.</p>
            <p>Panel administrasi tersedia di <a href="/admin/">/admin/</a>.</p>
        </body>
        </html>
        """,
        content_type="text/html; charset=utf-8",
    )


urlpatterns = [
    path("", home, name="home"),
    path("admin/", admin.site.urls),
]

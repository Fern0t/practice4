from django.db import connection
from django.http import HttpResponse
from django.urls import path


def index(request):
    with connection.cursor() as cursor:
        if connection.vendor == "postgresql":
            cursor.execute("SELECT version()")
        else:
            cursor.execute("SELECT 'SQLite ' || sqlite_version()")
        db_version = cursor.fetchone()[0]
    html = (
        "<h1>Django работает в Docker!</h1>"
        f"<p>База данных: <b>{connection.vendor}</b></p>"
        f"<p>{db_version}</p>"
    )
    return HttpResponse(html)


urlpatterns = [path("", index)]

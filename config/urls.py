from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from courses import views as courses_views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", courses_views.home_view, name="home"),
    path("accounts/", include("accounts.urls")),
    path("courses/", include("courses.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.BASE_DIR / "static")

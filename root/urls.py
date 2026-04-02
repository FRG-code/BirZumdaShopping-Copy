from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

from app.views import IndexView, MahsulotlarView, MahsulotlarDetailView, BlogView, AloqaView, Biz_haqimizdaView
from root import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', IndexView.as_view(), name='index'),
    path('mahsulotlar/', MahsulotlarView.as_view(), name='mahsulotlar'),
    path('mahsulotlar-detail/<int:pk>/', MahsulotlarDetailView.as_view(), name='mahsulotlar-detail'),
    path('blog/', BlogView.as_view(), name='blog'),
    path('aloqa/', AloqaView.as_view(), name='aloqa'),
    path('biz-haqimizda/', Biz_haqimizdaView.as_view(), name='biz-haqimizda'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

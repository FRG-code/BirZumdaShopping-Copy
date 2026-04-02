from django.views.generic import TemplateView, ListView, DetailView
from app.models import Product, Post # Post modelini import qildik

class IndexView(TemplateView):
    template_name = 'index.html'

class MahsulotlarView(ListView):
    template_name = 'mahsulotlar.html'
    context_object_name = 'products'
    paginate_by = 4
    queryset = Product.objects.all()

class MahsulotlarDetailView(DetailView):
    template_name = 'mahsulot-detail.html'
    model = Product
    context_object_name = 'product'

class BlogView(ListView):
    template_name = 'blog.html'
    model = Post
    context_object_name = 'posts'
    paginate_by = 3

class Biz_haqimizdaView(TemplateView):
    template_name = 'biz-haqimizda.html'

class AloqaView(TemplateView):
    template_name = 'aloqa.html'
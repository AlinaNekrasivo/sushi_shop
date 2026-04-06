from django.shortcuts import render
from django.views.generic import ListView
from django.views.generic import DetailView
from .models import Product, News

# Главная страница
def home(request):
    products = Product.objects.all()[:8]  # Показываем 8 товаров
    return render(request, 'main/home.html', {'products': products})

# О компании
def about(request):
    return render(request, 'main/about.html')

# Новости
def news(request):
    news_list = News.objects.all()
    return render(request, 'main/news.html', {'news_list': news_list})

# Каталог товаров с фильтрацией
class CatalogView(ListView):
    model = Product
    template_name = 'main/catalog.html'
    context_object_name = 'products'
    
    def get_queryset(self):
        queryset = super().get_queryset()
        sort = self.request.GET.get('sort')
        if sort == 'price_asc':
            queryset = queryset.order_by('price')
        elif sort == 'price_desc':
            queryset = queryset.order_by('-price')
        else:
            queryset = queryset.order_by('name')  # по умолчанию по названию
        return queryset
    
class ProductDetailView(DetailView):
    model = Product
    template_name = 'main/product_detail.html'
    context_object_name = 'product'
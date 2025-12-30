from django.shortcuts import render
from .models import Product, Category
from django.db.models import Q

def home(request):
    products = Product.objects.all()
    categories = Category.objects.all()

    # GET PARAMS
    category_slug = request.GET.get('category')
    query = request.GET.get('q')

    # CATEGORY FILTER
    if category_slug:
        products = products.filter(category__slug=category_slug)

    # SEARCH FILTER
    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query)
        )

    context = {
        'products': products,
        'categories': categories,
        'active_category': category_slug,
        'search_query': query,
    }

    return render(request, 'store/home.html', context)

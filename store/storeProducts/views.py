from django.shortcuts import render, HttpResponseRedirect
from storeProducts.models import ProductCategory, Product, Basket
from users.models import User
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
def products(request, category_id=None, page_number=1):
    products = Product.objects.filter(category_id=category_id) if category_id  else Product.objects.all()
    
    per_page = 3
    paginator = Paginator(products, per_page)
    products_paginator = paginator.page(page_number)
       
    
        
    context = {
        'title': '1-23 Aisha StoreCatalog',
        'categories': ProductCategory.objects.all(), 'products': products_paginator,}
    return render(request, "storeProducts/products.html", context)

def index(request):
    context = {
        'title': '1-23 Store',
        'welcome_message': 'Welcome to 1-23 Store!',
    }
    return render(request, 'storeProducts/index.html', context)
@login_required
def basket_add(request, product_id):
    product = Product.objects.get(id=product_id)
    basket = Basket.objects.filter(user=request.user, product=product)
    
    if not basket.exists():
        Basket.objects.create(user=request.user, product=product, quantity=1)
        
    else:
        basket=basket.first()
        basket.quantity += 1
        basket.save()
    return HttpResponseRedirect(request.META['HTTP_REFERER'])
@login_required

def basket_remove(request, basket_id):
    basket = Basket.objects.get(id=basket_id)
    basket.delete()
    return HttpResponseRedirect(request.META['HTTP_REFERER'])
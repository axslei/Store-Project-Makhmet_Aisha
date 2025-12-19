
from django.urls import path, include
from storeProducts.views import index, products, basket_add, basket_remove
app_name = "storeProducts"
urlpatterns = [  
    path('', index, name='main'),
    path('products/', products,  name='products'),
    path('category/<int:category_id>/', products,  name='category'),
    path('page/<int:page_number>/', products,  name='paginator'),
    path('basket/add/<int:product_id>/', basket_add,  name='basket_add'),
    path('basket/remove/<int:basket_id>/', basket_remove,  name='basket_remove'),]

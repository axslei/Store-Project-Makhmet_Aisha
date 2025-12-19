from django.contrib import admin
from storeProducts.models import Product, ProductCategory, Basket

admin.site.register(ProductCategory)

class BasketInline(admin.TabularInline):
    model = Basket
    fields = ('product', 'quantity', 'created_timestamp')
    readonly_fields = ('created_timestamp', )
    extra = 0

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'quantity', 'category')
    fields = ('name', 'description', ('price', 'quantity'), 'image', 'category')
    readonly_fields = ('description', )
    search_fields = ('name', )
    ordering = ('-name', )
    inlines = (BasketInline,)

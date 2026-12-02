from django.contrib import admin
from .models import Supplier, Input, Movement, Recipe, RecipeInput

class RecipeInputInline(admin.TabularInline):
    model = RecipeInput
    extra = 1

@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ('name', 'document', 'city', 'state', 'phone')
    search_fields = ('name', 'document', 'city')

@admin.register(Input)
class InputAdmin(admin.ModelAdmin):
    list_display = ('name', 'type', 'unit_price', 'stock_quantity', 'minimum_stock')
    list_filter = ('type',)
    search_fields = ('name',)

@admin.register(Movement)
class MovementAdmin(admin.ModelAdmin):
    list_display = ('input_item', 'movement_type', 'quantity', 'timestamp', 'user')
    list_filter = ('movement_type', 'timestamp')
    search_fields = ('input_item__name', 'user__username')

@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at', 'total_cost')
    inlines = [RecipeInputInline]

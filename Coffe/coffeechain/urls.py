from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.dashboard, name='dashboard'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('suppliers/', views.SupplierListView.as_view(), name='supplier_list'),
    path('suppliers/add/', views.SupplierCreateView.as_view(), name='supplier_add'),
    path('suppliers/<int:pk>/edit/', views.SupplierUpdateView.as_view(), name='supplier_edit'),
    path('suppliers/<int:pk>/delete/', views.SupplierDeleteView.as_view(), name='supplier_delete'),
    path('inputs/', views.InputListView.as_view(), name='input_list'),
    path('inputs/add/', views.InputCreateView.as_view(), name='input_add'),
    path('inputs/<int:pk>/edit/', views.InputUpdateView.as_view(), name='input_edit'),
    path('inputs/<int:pk>/delete/', views.InputDeleteView.as_view(), name='input_delete'),
    path('movements/', views.MovementListView.as_view(), name='movement_list'),
    path('movements/add/', views.MovementCreateView.as_view(), name='movement_add'),
    path('recipes/', views.RecipeListView.as_view(), name='recipe_list'),
    path('recipes/add/', views.RecipeCreateView.as_view(), name='recipe_add'),
    path('recipes/<int:pk>/edit/', views.RecipeUpdateView.as_view(), name='recipe_edit'),
    path('recipes/<int:pk>/delete/', views.RecipeDeleteView.as_view(), name='recipe_delete'),
    path('recipes/<int:pk>/simulate/', views.recipe_simulate, name='recipe_simulate'),
    path('recipes/inspiration/', views.recipe_inspiration, name='recipe_inspiration'),
    path('recipes/import/', views.import_recipe_base, name='recipe_import'),
]

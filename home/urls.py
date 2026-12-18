

from django.urls import path
from . import views


urlpatterns = [

    path('', views.home, name='home'),

    path('add-recipe/', views.add_recipe, name='add_recipe'),

    path('recipes/', views.recipe_list, name='recipe_list'),

    path('recipe/<int:recipe_id>/', views.recipe_detail, name='recipe_detail'),

    path('recipe/<int:recipe_id>/edit/', views.edit_recipe, name='edit_recipe'),

    path('recipe/<int:recipe_id>/delete/', views.delete_recipe, name='delete_recipe'),

    path('search/', views.search_recipe, name='search_recipe'),

    path('category/', views.filter_category, name='filter_category'),

]

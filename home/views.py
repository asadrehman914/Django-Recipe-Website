
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required

from .models import Recipe
from .forms import RecipeForm


def home(request):
    return render(request, 'home/home.html')


@staff_member_required(login_url='/admin/login/')
def add_recipe(request):

    if request.method == 'POST':
        form = RecipeForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('recipe_list')
    else:
        form = RecipeForm()

    return render(request, 'home/add_recipe.html', {'form': form})


def recipe_list(request):

    recipes = Recipe.objects.all().order_by('-created_at')

    return render(
        request,
        'home/recipe_list.html',
        {'recipes': recipes}
    )


def recipe_detail(request, recipe_id):

    recipe = get_object_or_404(Recipe, id=recipe_id)

    return render(
        request,
        'home/recipe_detail.html',
        {'recipe': recipe}
    )


@staff_member_required(login_url='/admin/login/')
def edit_recipe(request, recipe_id):

    recipe = get_object_or_404(Recipe, id=recipe_id)

    if request.method == 'POST':
        form = RecipeForm(
            request.POST,
            request.FILES,
            instance=recipe
        )

        if form.is_valid():
            form.save()
            return redirect('recipe_detail', recipe_id=recipe.id)

    else:
        form = RecipeForm(instance=recipe)

    return render(
        request,
        'home/edit_recipe.html',
        {'form': form, 'recipe': recipe}
    )


@staff_member_required(login_url='/admin/login/')
def delete_recipe(request, recipe_id):

    recipe = get_object_or_404(Recipe, id=recipe_id)

    if request.method == 'POST':
        recipe.delete()
        return redirect('recipe_list')

    return render(
        request,
        'home/delete_recipe.html',
        {'recipe': recipe}
    )


def search_recipe(request):

    query = request.GET.get('q', '').strip()

    recipes = Recipe.objects.filter(
        name__icontains=query
    ).order_by('-created_at')

    return render(
        request,
        'home/recipe_list.html',
        {'recipes': recipes, 'query': query}
    )


def filter_category(request):

    category = request.GET.get('category', '')

    recipes = Recipe.objects.filter(
        category__iexact=category
    ).order_by('-created_at')

    return render(
        request,
        'home/recipe_list.html',
        {'recipes': recipes, 'selected_category': category}
    )

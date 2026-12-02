from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import F
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.views.decorators.http import require_http_methods
from .models import Supplier, Input, Movement, Recipe, RecipeInput
from .forms import (
    LoginForm,
    SupplierForm,
    InputForm,
    MovementForm,
    RecipeForm,
    RecipeInputFormSet,
)
from .services import get_dollar_quote, get_coffee_inspiration


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    form = LoginForm(request.POST or None)
    error = None
    if request.method == 'POST' and form.is_valid():
        user = authenticate(
            request,
            username=form.cleaned_data['username'],
            password=form.cleaned_data['password'],
        )
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        error = 'Usuário ou senha inválidos.'

    return render(request, 'core/login.html', {'form': form, 'error': error})


def logout_view(request):
    logout(request)
    return redirect('login')


def permission_denied_view(request, exception=None):
    return render(request, 'core/403.html', status=403)


@login_required
def dashboard(request):
    dollar_quote = get_dollar_quote()
    total_items = Input.objects.count()
    total_recipes = Recipe.objects.count()
    low_stock = Input.objects.filter(stock_quantity__lte=F('minimum_stock')).count()
    inputs = Input.objects.all()
    return render(request, 'core/dashboard.html', {
        'dollar_quote': dollar_quote,
        'total_items': total_items,
        'total_recipes': total_recipes,
        'low_stock': low_stock,
        'inputs': inputs,
    })


class SupplierListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Supplier
    template_name = 'core/supplier_list.html'
    permission_required = 'core.view_supplier'


class SupplierCreateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, CreateView):
    model = Supplier
    form_class = SupplierForm
    template_name = 'core/supplier_form.html'
    success_url = reverse_lazy('supplier_list')
    success_message = 'Fornecedor cadastrado com sucesso.'
    permission_required = 'core.add_supplier'


class SupplierUpdateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Supplier
    form_class = SupplierForm
    template_name = 'core/supplier_form.html'
    success_url = reverse_lazy('supplier_list')
    success_message = 'Fornecedor atualizado com sucesso.'
    permission_required = 'core.change_supplier'


class SupplierDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Supplier
    template_name = 'core/confirm_delete.html'
    success_url = reverse_lazy('supplier_list')
    permission_required = 'core.delete_supplier'


class InputListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Input
    template_name = 'core/input_list.html'
    permission_required = 'core.view_input'


class InputCreateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, CreateView):
    model = Input
    form_class = InputForm
    template_name = 'core/input_form.html'
    success_url = reverse_lazy('input_list')
    success_message = 'Insumo cadastrado com sucesso.'
    permission_required = 'core.add_input'


class InputUpdateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Input
    form_class = InputForm
    template_name = 'core/input_form.html'
    success_url = reverse_lazy('input_list')
    success_message = 'Insumo atualizado com sucesso.'
    permission_required = 'core.change_input'


class InputDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Input
    template_name = 'core/confirm_delete.html'
    success_url = reverse_lazy('input_list')
    permission_required = 'core.delete_input'


class MovementListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Movement
    template_name = 'core/movement_list.html'
    permission_required = 'core.view_movement'


class MovementCreateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, CreateView):
    model = Movement
    form_class = MovementForm
    template_name = 'core/movement_form.html'
    success_url = reverse_lazy('movement_list')
    success_message = 'Movimentação registrada com sucesso.'
    permission_required = 'core.add_movement'

    def form_valid(self, form):
        movement = form.save(commit=False)
        movement.user = self.request.user
        movement.save()
        return redirect(self.success_url)


class RecipeListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Recipe
    template_name = 'core/recipe_list.html'
    permission_required = 'core.view_recipe'


class RecipeCreateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, CreateView):
    model = Recipe
    form_class = RecipeForm
    template_name = 'core/recipe_form.html'
    success_url = reverse_lazy('recipe_list')
    success_message = 'Receita criada com sucesso.'
    permission_required = 'core.add_recipe'

    def get_context_data(self, **kwargs):
        data = super().get_context_data(**kwargs)
        if self.request.POST:
            data['inputs'] = RecipeInputFormSet(self.request.POST)
        else:
            data['inputs'] = RecipeInputFormSet()
        return data

    def form_valid(self, form):
        context = self.get_context_data()
        inputs = context['inputs']
        self.object = form.save()
        if inputs.is_valid():
            inputs.instance = self.object
            inputs.save()
        return super().form_valid(form)


class RecipeUpdateView(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Recipe
    form_class = RecipeForm
    template_name = 'core/recipe_form.html'
    success_url = reverse_lazy('recipe_list')
    success_message = 'Receita atualizada com sucesso.'
    permission_required = 'core.change_recipe'

    def get_context_data(self, **kwargs):
        data = super().get_context_data(**kwargs)
        if self.request.POST:
            data['inputs'] = RecipeInputFormSet(self.request.POST, instance=self.object)
        else:
            data['inputs'] = RecipeInputFormSet(instance=self.object)
        return data

    def form_valid(self, form):
        context = self.get_context_data()
        inputs = context['inputs']
        self.object = form.save()
        if inputs.is_valid():
            inputs.instance = self.object
            inputs.save()
        return super().form_valid(form)


class RecipeDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Recipe
    template_name = 'core/confirm_delete.html'
    success_url = reverse_lazy('recipe_list')
    permission_required = 'core.delete_recipe'


@login_required
def recipe_simulate(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    missing_items = []
    for item in recipe.recipeinput_set.select_related('input_item'):
        required = item.quantity
        available = item.input_item.stock_quantity
        if available < required:
            missing_items.append(
                f'{item.input_item.name} (Faltam {required - available:.3f})'
            )

    if missing_items:
        message = 'Erro: Estoque insuficiente de ' + ' e '.join(missing_items)
        return render(request, 'core/recipe_simulate.html', {'recipe': recipe, 'error': message})
    return render(request, 'core/recipe_simulate.html', {'recipe': recipe, 'message': 'Estoque verificado com sucesso! Insumos disponíveis para produção.'})


@login_required
@permission_required('core.add_recipe', raise_exception=True)
def recipe_inspiration(request):
    inspirations = get_coffee_inspiration()
    return render(request, 'core/recipe_inspiration.html', {'inspirations': inspirations})


@login_required
@permission_required('core.add_recipe', raise_exception=True)
@require_http_methods(['POST'])
def import_recipe_base(request):
    coffee_id = request.POST.get('coffee_id')
    inspirations = get_coffee_inspiration()
    base = next((item for item in inspirations if str(item.get('id')) == str(coffee_id)), None)
    if base is None:
        return redirect('recipe_inspiration')
    recipe = Recipe.objects.create(name=base.get('title', 'Nova Receita'), description=base.get('description', ''))
    return redirect('recipe_edit', pk=recipe.pk)

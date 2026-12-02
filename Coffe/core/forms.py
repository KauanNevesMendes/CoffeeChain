from django import forms
from .models import Supplier, Input, Movement, Recipe, RecipeInput

class LoginForm(forms.Form):
    username = forms.CharField(label='Usuário', max_length=150)
    password = forms.CharField(label='Senha', widget=forms.PasswordInput)

class SupplierForm(forms.ModelForm):
    class Meta:
        model = Supplier
        fields = ['name', 'document', 'city', 'state', 'phone']
        widgets = {
            'document': forms.TextInput(attrs={'placeholder': 'CNPJ ou CPF'}),
        }

class InputForm(forms.ModelForm):
    class Meta:
        model = Input
        fields = ['name', 'type', 'unit_price', 'minimum_stock', 'stock_quantity']

class MovementForm(forms.ModelForm):
    class Meta:
        model = Movement
        fields = ['input_item', 'movement_type', 'quantity']

class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields = ['name', 'description']

class RecipeInputForm(forms.ModelForm):
    class Meta:
        model = RecipeInput
        fields = ['input_item', 'quantity']

RecipeInputFormSet = forms.inlineformset_factory(
    Recipe,
    RecipeInput,
    form=RecipeInputForm,
    extra=1,
    can_delete=True,
)

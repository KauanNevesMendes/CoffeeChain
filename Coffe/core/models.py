from django.db import models
from django.contrib.auth.models import User

class Supplier(models.Model):
    name = models.CharField('Razão Social', max_length=200)
    document = models.CharField('CNPJ/CPF', max_length=20, unique=True)
    city = models.CharField('Cidade', max_length=120)
    state = models.CharField('Estado', max_length=2)
    phone = models.CharField('Telefone', max_length=20)

    def __str__(self):
        return self.name

class Input(models.Model):
    TYPE_CHOICES = [
        ('ARABICA', 'Grão Arábica'),
        ('ROBUSTA', 'Grão Robusta'),
        ('PACKAGING', 'Embalagem'),
        ('FLAVOR', 'Aromatizante'),
    ]

    name = models.CharField('Nome', max_length=200)
    type = models.CharField('Tipo', max_length=20, choices=TYPE_CHOICES)
    unit_price = models.DecimalField('Preço Unitário', max_digits=12, decimal_places=4)
    minimum_stock = models.DecimalField('Estoque Mínimo Recomendável', max_digits=12, decimal_places=3)
    stock_quantity = models.DecimalField('Quantidade em Estoque', max_digits=12, decimal_places=3, default=0)

    def __str__(self):
        return self.name

    def clean(self):
        from django.core.exceptions import ValidationError
        if self.unit_price < 0:
            raise ValidationError({'unit_price': 'O preço unitário não pode ser negativo.'})
        if self.minimum_stock < 0:
            raise ValidationError({'minimum_stock': 'O estoque mínimo não pode ser negativo.'})

    @property
    def below_minimum(self):
        return self.stock_quantity <= self.minimum_stock

class Movement(models.Model):
    MOVEMENT_CHOICES = [('IN', 'Entrada'), ('OUT', 'Saída')]

    input_item = models.ForeignKey(Input, on_delete=models.CASCADE, verbose_name='Insumo')
    movement_type = models.CharField('Tipo', max_length=3, choices=MOVEMENT_CHOICES)
    quantity = models.DecimalField('Quantidade', max_digits=12, decimal_places=3)
    timestamp = models.DateTimeField('Data/Hora', auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name='Usuário')

    def __str__(self):
        return f'{self.input_item} - {self.get_movement_type_display()} ({self.quantity})'

    def save(self, *args, **kwargs):
        if self.pk is None:
            if self.movement_type == 'IN':
                self.input_item.stock_quantity += self.quantity
            else:
                self.input_item.stock_quantity -= self.quantity
            self.input_item.save()
        super().save(*args, **kwargs)

class Recipe(models.Model):
    name = models.CharField('Nome', max_length=200)
    description = models.TextField('Descrição', blank=True)
    inputs = models.ManyToManyField(Input, through='RecipeInput', verbose_name='Insumos')
    created_at = models.DateTimeField('Criado em', auto_now_add=True)

    def __str__(self):
        return self.name

    @property
    def total_cost(self):
        return sum(item.total_cost for item in self.recipeinput_set.all())

class RecipeInput(models.Model):
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE)
    input_item = models.ForeignKey(Input, on_delete=models.CASCADE)
    quantity = models.DecimalField('Quantidade Necessária', max_digits=12, decimal_places=3)

    class Meta:
        unique_together = ('recipe', 'input_item')

    @property
    def total_cost(self):
        return self.input_item.unit_price * self.quantity

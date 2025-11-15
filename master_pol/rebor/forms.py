from django import forms
from .models import Partneri, TipProdukcii, MaterialType

# Форма партнера
class PartnerForm(forms.ModelForm):
    reiting = forms.IntegerField(
        min_value=0, # запрет отрицательных значений
        max_value=10, # макс допустимое
        label="Рейтинг" # название поля в форме
    )
    class Meta:
        model = Partneri
        fields = '__all__' # выводим все поля модели в форму

# Форма расчета материала
class MaterialCalcForm(forms.Form):
    # Выбор типа продукции из модели TipProdukcii
    product_type = forms.ModelChoiceField(
        queryset=TipProdukcii.objects.all(),
        label="Тип продукции"
    )
    # Выбор типа материала из модели MaterialType
    material_type = forms.ModelChoiceField(
        queryset=MaterialType.objects.all(),
        label="Тип материала"
    )
    product_quantity = forms.IntegerField(min_value=1, label="Количество продукции")
    param1 = forms.FloatField(min_value=0.01, label="Параметр 1")
    param2 = forms.FloatField(min_value=0.01, label="Параметр 2")

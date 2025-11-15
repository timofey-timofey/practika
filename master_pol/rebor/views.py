from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum
import math
from .models import Partneri, ProduktPartnera, TipProdukcii, MaterialType
from .forms import PartnerForm, MaterialCalcForm


#   функция скидки партнера
def calculate_discount(total):
    if total > 300000:
        return 15
    if total > 50000:
        return 10
    if total > 10000:
        return 5
    return 0


#   Список партнеров
def partners_list(request):
    partners = Partneri.objects.all()
    partners_data = []

    # Формирование данных партнеров
    for partner in partners:
        # Подсчет общего количества проданной продукции
        total_sales = ProduktPartnera.objects.filter(
            naimenovanie_partnera=partner
        ).aggregate(Sum("kolichestvo_produkcii"))["kolichestvo_produkcii__sum"] or 0

        # Добавляем в список данные по партнёру
        partners_data.append({
            "partner": partner,
            "total_quantity": total_sales,
            "discount": calculate_discount(total_sales)
        })

    # Блок расчета материалов
    form = MaterialCalcForm(request.POST or None)
    result = None

    # Если была нажата кнопка рассчитать
    if request.method == "POST" and form.is_valid():
        product_type = form.cleaned_data["product_type"]
        material_type = form.cleaned_data["material_type"]
        qty = form.cleaned_data["product_quantity"]
        p1 = form.cleaned_data["param1"]
        p2 = form.cleaned_data["param2"]

        # Запускаем расчёт
        result = calculate_required_material(
            product_type.id,
            material_type.id,
            qty,
            p1,
            p2
        )

    # Вывод списка и форму расчёта
    return render(request, "partners_list.html", {
        "partners_data": partners_data,
        "form": form,
        "result": result,
    })



#   добавление партнера
def partner_add(request):
    form = PartnerForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("/partners/")
    return render(request, "partner_edit.html", {"form": form, "is_new": True})



#   редактирование партнера
def partner_edit(request, pk):
    partner = get_object_or_404(Partneri, id=pk)
    form = PartnerForm(request.POST or None, instance=partner)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("/partners/")

    return render(request, "partner_edit.html", {
        "form": form,
        "is_new": False,
        "partner": partner
    })


#   история продаж партнера
def partner_history(request, pk):
    partner = get_object_or_404(Partneri, id=pk)
    history = ProduktPartnera.objects.filter(naimenovanie_partnera=partner)

    return render(request, "partner_history.html", {"history": history})


#   функция расчет материала
def calculate_required_material(product_type_id, material_type_id, product_quantity, param1, param2):
    try:
        product_type = TipProdukcii.objects.get(id=product_type_id)
        material_type = MaterialType.objects.get(id=material_type_id)

        if (  # Проверка корректности данных
            product_quantity <= 0 or
            param1 <= 0 or
            param2 <= 0 or
            product_type.koefficient_tipa_produkcii <= 0 or
            material_type.scrap_percent < 0
        ):
            return -1

        # Материал на единицу продукции
        material_per_unit = param1 * param2 * float(product_type.koefficient_tipa_produkcii)
        total_material = material_per_unit * product_quantity

        # Учёт процента брака
        defect_rate = float(material_type.scrap_percent) / 100.0
        material_with_defect = total_material / (1 - defect_rate)

        return int(math.ceil(material_with_defect))

    except: # Любая ошибка — возвращаем -1
        return -1

# страница расчета материала
def material_calc_view(request):
    result = None
    form = MaterialCalcForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        product_type = form.cleaned_data["product_type"]
        material_type = form.cleaned_data["material_type"]
        qty = form.cleaned_data["product_quantity"]
        p1 = form.cleaned_data["param1"]
        p2 = form.cleaned_data["param2"]

        result = calculate_required_material(
            product_type.id,
            material_type.id,
            qty,
            p1,
            p2
        )

    return render(request, "material_calc.html", {
        "form": form,
        "result": result
    })

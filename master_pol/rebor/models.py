from django.db import models


# Тип продукции
class TipProdukcii(models.Model):
    tip_produkcii = models.CharField(max_length=100) # Название типа продукции макс длина 100
    koefficient_tipa_produkcii = models.DecimalField(max_digits=5, decimal_places=2)

    # нормальное отображение объекта
    def __str__(self):
        return self.tip_produkcii

# Продукция
class Produkcii(models.Model):
    tip_produkcii = models.ForeignKey(TipProdukcii, on_delete=models.CASCADE) # Тип продукции
    naimenovanie = models.CharField(max_length=200) # Наименование продукции
    artukul = models.CharField(max_length=100) # Артикул продукции
    minimalnaya_stoimost_dlya_partnera = models.DecimalField(max_digits=10, decimal_places=2) # Минимальная стоимость для партнёра

    # нормальное отображение объекта
    def __str__(self):
        return self.naimenovanie

# Модель регион
class Region(models.Model):
    nazvanie = models.CharField(max_length=100)

    # нормальное отображение объекта
    def __str__(self):
        return self.nazvanie

# Модель город
class Gorod(models.Model):
    nazvanie = models.CharField(max_length=100)

    # нормальное отображение объекта
    def __str__(self):
        return self.nazvanie

# МОдель улица
class Ulica(models.Model):
    nazvanie = models.CharField(max_length=100)

    # нормальное отображение объекта
    def __str__(self):
        return self.nazvanie

# Модель адресс
class Adres(models.Model):
    region = models.ForeignKey(Region, on_delete=models.CASCADE) #пишется id региона
    gorod = models.ForeignKey(Gorod, on_delete=models.CASCADE) #пишется id города
    ulica = models.ForeignKey(Ulica, on_delete=models.CASCADE) ##пишется id улицы
    dom = models.CharField(max_length=20)
    indeks = models.CharField(max_length=10)

    # нормальное отображение объекта
    def __str__(self):
        return f"{self.region}, {self.gorod}, {self.ulica}, {self.dom}"

# Модель тип партнера
class TipPartnera(models.Model):
    tip_partnera = models.CharField(max_length=100)

    # нормальное отображение объекта
    def __str__(self):
        return self.tip_partnera

# Модель директор
class Direktor(models.Model):
    familiya = models.CharField(max_length=100)
    imya = models.CharField(max_length=100)
    otchestvo = models.CharField(max_length=100, blank=True, null=True)

    # нормальное отображение объекта
    def __str__(self):
        if self.otchestvo:
            return f"{self.familiya} {self.imya} {self.otchestvo}"
        return f"{self.familiya} {self.imya}"

# Партнеры
class Partneri(models.Model):
    tip_partnera = models.ForeignKey(TipPartnera, on_delete=models.CASCADE) #id типа партнера
    naimenovanie_partnera = models.CharField(max_length=200)
    direktor = models.ForeignKey(Direktor, on_delete=models.CASCADE) #id директора
    email_partnera = models.EmailField()
    telefon_partnera = models.CharField(max_length=20)
    adres = models.ForeignKey(Adres, on_delete=models.CASCADE) #id адреса
    inn = models.CharField(max_length=12)
    reiting = models.IntegerField()

    # нормальное отображение объекта
    def __str__(self):
        return self.naimenovanie_partnera

# Продукт партнера
class ProduktPartnera(models.Model):
    produkt = models.ForeignKey(Produkcii, on_delete=models.CASCADE) # берет id продукции
    naimenovanie_partnera = models.ForeignKey(Partneri, on_delete=models.CASCADE) #берет id партнера
    kolichestvo_produkcii = models.PositiveIntegerField()
    data_prodazhi = models.DateField()

    # нормальное отображение объекта
    def __str__(self):
        return f"{self.produkt.naimenovanie} — {self.kolichestvo_produkcii}"

#Тип материала
class MaterialType(models.Model):
    name = models.CharField(max_length=100)
    scrap_percent = models.DecimalField(max_digits=5, decimal_places=2)

    # нормальное отображение объекта
    def __str__(self):
        return self.name

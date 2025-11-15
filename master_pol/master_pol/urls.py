from django.contrib import admin
from django.urls import path
from rebor import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.partners_list),

    # Партнёры
    path('partners/', views.partners_list),
    path('partners/add/', views.partner_add),
    path('partners/<int:pk>/edit/', views.partner_edit),
    path('partners/<int:pk>/history/', views.partner_history),

    # Расчёт материала
    path('material/calc/', views.material_calc_view),
]

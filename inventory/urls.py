from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_product, name='add'),
    path('delete/<int:id>/', views.delete_product, name='delete'),
    path('update/<int:id>/', views.update_product, name='update' ),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('export-pdf/', views.export_pdf, name='export_pdf'),

]
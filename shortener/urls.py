from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('manage/', views.manage_urls, name='manage_urls'),
    path('shorten/', views.shorten_url, name='shorten_url'),
    path('delete/<str:short_code>/', views.delete_url, name='delete_url'),
    path('qr/<str:short_code>/', views.generate_qr, name='generate_qr'),
    path('<str:short_code>/', views.redirect_url, name='redirect_url'),
]
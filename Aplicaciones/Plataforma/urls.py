from django.urls import path
from . import views
urlpatterns=[
    path('',views.login),
    path('registrarReserva/',views.registrarReserva),
    path('edicionReserva/<codigo>',views.edicionReserva),
    path('borrarReserva/<codigo>',views.borrarReserva),
    path('editarReserva/',views.editarReserva),
    path('loguearse/',views.chequearUsuarios),
    path('inicio/',views.home),
    path('registrarse/',views.registrarse),
    path('registro/',views.registro),
    path('agregar/<int:producto_id>/', views.agregar_producto, name="Add"),
    path('eliminar/<int:producto_id>/', views.eliminar_producto, name="Del"),
    path('restar/<int:producto_id>/', views.restar_producto, name="Sub"),
    path('limpiar/', views.limpiar_carrito, name="CLS"),
    path('carrito/', views.ver_carrito)

]

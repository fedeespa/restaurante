from django.shortcuts import redirect, render
from .models import Reservas, Usuarios, Producto
from .carrito import Carrito

# Create your views here.
def home(request):
    reservaslistadas=Reservas.objects.all()
    return render(request,"gestionReservas.html",{"reservas":reservaslistadas})
def registrarReserva(request):
    codigo=request.POST['txtcodigo']
    nombre=request.POST['txtnombre']
    fecha=request.POST['txtfecha']
    hora=request.POST['txthora']
    personas=request.POST['txtpersonas']
    reserva=Reservas.objects.create(codigo=codigo,nombre=nombre,fecha=fecha,hora=hora,personas=personas)
    return redirect('/inicio')
def borrarReserva(request,codigo):
    reserva=Reservas.objects.get(codigo=codigo)
    reserva.delete()
    return redirect('/inicio')
def edicionReserva(request,codigo):
    reserva=Reservas.objects.get(codigo=codigo)
    return render(request,"edicionReserva.html",{'reserva':reserva})
def editarReserva(request):
    codigo=request.POST['txtcodigo']
    nombre=request.POST['txtnombre']
    fecha=request.POST['txtfecha']
    hora=request.POST['txthora']
    personas=request.POST['txtpersonas']
    reserva=Reservas.objects.get(codigo=codigo)
    reserva.nombre=nombre
    reserva.fecha=fecha
    reserva.hora=hora
    reserva.personas=personas
    reserva.save()
    return redirect('/inicio')

def login(request):
    return render(request,"login.html")

def chequearUsuarios(request):
    nombre=request.POST['nombre']
    contra=request.POST['contra']
    try:
        chequeo=Usuarios.objects.get(nombre=nombre,clave=contra)
        return redirect('/inicio')
    except:
        return redirect('/')

def registrarse(request):
    return render(request,"registrarse.html")

def registro(request):
    flag=False
    nombre=request.POST['nombre']
    contra=request.POST['contra']
    try:
        usuarioNuevo=Usuarios.objects.create(nombre=nombre,clave=contra)
        return redirect('/')
    except:
        flag=True
        return render(request,"registrarse.html",{"flag":flag})



# ... tus vistas existentes de reservas, login y registro ...

def agregar_producto(request, producto_id):
    carrito = Carrito(request)
    producto = Producto.objects.get(id=producto_id)
    carrito.agregar(producto=producto)
    return redirect('/carrito')

def eliminar_producto(request, producto_id):
    carrito = Carrito(request)
    producto = Producto.objects.get(id=producto_id)
    carrito.eliminar(producto=producto)
    return redirect('/carrito')

def restar_producto(request, producto_id):
    carrito = Carrito(request)
    producto = Producto.objects.get(id=producto_id)
    carrito.restar(producto=producto)
    return redirect('/carrito')

def limpiar_carrito(request):
    carrito = Carrito(request)
    carrito.limpiar()
    return redirect('/carrito')

def home(request):
    reservaslistadas = Reservas.objects.all()
    
    return render(request, "gestionReservas.html", {
        "reservas": reservaslistadas,
        
    })

def ver_carrito(request):
    productos = Producto.objects.all()
    return render(request, "gestionProductos.html",{"productos": productos})
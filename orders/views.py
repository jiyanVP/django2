from django.shortcuts import render,redirect
from django.views import View
from .models import Homes

class ListView(View):
    def get(self,request):
        house = Homes.objects.all()
        return render(request, 'index.html', {'house': house})

class DetailView(View):
    def get(self,request,pk):
        house = Homes.objects.filter(id=pk).first()
        return render(request, 'details.html', {'house':house})

class CreateView(View):
    def get(self,request):
        return render(request, 'create_orders.html')

    def post(self,request):
        city = request.POST.get('city')
        address = request.POST.get('address')
        rooms = request.POST.get('rooms')
        price = request.POST.get('price')
        phone_number = request.POST.get('phone_number')

        homes = Homes.objects.create(
            city = city,
            address = address,
            rooms = rooms,
            price = price,
            phone_number = phone_number
        )
        homes.save()
        return redirect('index')

class UpdateView(View):
    def get(self,request,pk):
        uy = Homes.objects.filter(id=pk).first()
        return render(request, 'update.html',{'uy':uy})

    def post(self,request,pk):
        uy = Homes.objects.filter(id=pk).first()

        uy.city = request.POST.get('city')
        uy.address = request.POST.get('address')
        uy.rooms = request.POST.get('rooms')
        uy.price = request.POST.get('price')
        uy.phone_number = request.POST.get('phone_number')

        uy.save()
        return redirect('index')

class DeleteView(View):
    def get(self,request,pk):
        uy = Homes.objects.filter(id=pk).first()
        uy.delete()
        return redirect('index')





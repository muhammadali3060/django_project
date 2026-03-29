from django.shortcuts import render

from django.http import HttpResponse,HttpRequest

cars = [
    {'id': 1, 'name': 'spark', 'year': '2024','color':'red'},
    {'id': 2, 'name': 'nexia', 'year': '2023','color':'blue'},
    {'id': 3, 'name': 'royce', 'year': '2020','color':'pink'},
    {'id': 4, 'name': 'rolls', 'year': '2000','color':'black'}
]

def home(request:HttpRequest):
    context={
        'cars':cars
    }
    return render(request,'main/index.html',context)

def car_detail(request,car_id):
    for car in cars:
        if car.get('id')==car_id:
            context={
                'car':car
            }
            return render(request,'main/detail.html',context)
    return HttpResponse('book not found',status=404)


def about(request:HttpRequest):
    return render(request,'main/about.html')

def talk(request:HttpRequest):
    return render(request,'main/talk.html')

def about_us(request):
    context = {
        "kompaniya": "Auto Center Uzbekistan",
        "manzil": "Toshkent shahri, Chilonzor tumani",
        "tel": "+998 90 123 45 67",
        "email": "info@autocenter.uz"
    }
    return render(request, 'about.html', context)
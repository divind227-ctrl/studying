from django.shortcuts import render, redirect

def details(request):
    data = {
        "name": "divin",
        "age": 25,
        "department": "IT"
    }
    return render(request, "home.html", data)
def car(request):
    car_models = {
        "car1": "bmw",
        "car2":"ford"
    }
    
    return render(request, "car.html", car_models )
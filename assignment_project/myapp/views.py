from django.shortcuts import render, redirect, get_object_or_404
from myapp.models import Person

def index(request):
    all_person = Person.objects.all().order_by('-id')
    return render(request, "index.html", {"all_person": all_person})

def form(request):
    if request.method == "POST":
        Person.objects.create(
            name=request.POST.get("name"),
            age=request.POST.get("age")
        )
        return redirect("/")
    return render(request, "form.html")

def edit(request, id):
    person = get_object_or_404(Person, id=id)
    if request.method == "POST":
        person.name = request.POST.get("name")
        person.age = request.POST.get("age")
        person.save()
        return redirect("/")
    return render(request, "edit.html", {"person": person})

def delete(request, id):
    person = get_object_or_404(Person, id=id)
    person.delete()
    return redirect("/")

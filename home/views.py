from django.shortcuts import render, HttpResponse, redirect
from .forms import (
    ContactCreationForm
)
# Create your views here.


def home(request):
    #contact form database
    # if request.method == 'POST':
    #     name == request.POST['name']
    #     email == request.POST['email']
    #     subject == request.POST['subject']
    #     message == request.POST['message']
    #     contact = models.Home(name=name, email=email, subject=subject, message=message)
    #     contact.save()
    return render(request, 'home.html')


def project(request):
    return render(request, 'project.html')


def contact(request):
    #contact form database
    if request.method == "POST":
        form = ContactCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
        return render(request,'home.html',{'form':form})
    form = ContactCreationForm()
    return render(request, 'home.html',{'form':form})


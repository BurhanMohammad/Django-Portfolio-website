from django.shortcuts import render, redirect, HttpResponse
from django.contrib import messages
from .models import Contact
from .forms import ContactForm
from home import models

# # Create your views here.
def home(request):
    return render(request, 'home.html')

def contact_view(request):
    if request.method == "POST":

        print(request.POST)
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message_text = request.POST.get("message")
        
        print(name, email, subject, message_text)  # debugging

        if not all([name, email, subject, message_text]):
            messages.error(request, "Form values not received!")
            return redirect("/#contact")
        
        # Save in DB
        Contact.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message_text,
        )

        messages.success(request, "Your message has been sent successfully!")
        return redirect('/#contact')     # redirect back to home page

    return redirect('/')

# def contact_view(request):
# #     #contact form database
#     if request.method == 'POST':
#         form = ContactForm(request.POST)
#         if form.is_valid():
#             form.save()
#             messages.success(request, "Message sent successfully!")
#             return redirect('contact')
#         else:
#             messages.error(request, "Please correct the errors!")
#     else:
#         form = ContactForm()
    
#     return render(request, 'home.html', {"form": form})              


# def home(request):
#     return render(request, 'home.html')


def project(request):
    return render(request, 'project.html')

#     #     name == request.POST['name']
#     #     email == request.POST['email']
#     #     subject == request.POST['subject']
#     #     message == request.POST['message']
#     #     contact = models.Home(name=name, email=email, subject=subject, message=message)
#     #     contact.save()
    # return render(request, 'home.html')


# def project(request):
#     return render(request, 'project.html')


# def contact(request):
#     #contact form database
#     if request.method == "POST":
#         name == request.POST['name']
#         email == request.POST['email']
#         object == request.POST['subject']
#         message == request.POST['message']
#         contact = models.Home(name=name, email=email, subject=object, message=message)
#         contact.save()
#     return render(request, 'home.html')


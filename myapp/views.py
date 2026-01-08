from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Contact

def home(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        percentage = request.POST.get('percentage')
        image=request.FILES.get('image')
        Contact.objects.create(name=name, 
                               email=email,
                               phone_number=phone_number,
                               percentage=percentage,
                               image=image)
        messages.success(request, " Student Contact saved successfully!")
        return redirect("home")
    

    contacts = Contact.objects.all()
    return render(request, 'home.html', {'contacts': contacts})

def edit_contact(request, id):
    contact = get_object_or_404(Contact, id=id)

    if request.method == "POST":
        contact.name = request.POST.get("name")
        contact.email = request.POST.get("email")
        contact.phone_number = request.POST.get("phone_number")
        contact.percentage = request.POST.get("percentage")

        if request.FILES.get("image"):
            contact.image = request.FILES.get("image")

        contact.save()
        messages.success(request, "Student updated successfully!")
        return redirect("home")

    return render(request, "edit.html", {"contact": contact}) 

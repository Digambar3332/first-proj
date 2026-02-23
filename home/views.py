from django.shortcuts import render, redirect
from datetime import datetime
from home.models import Contact
from django.contrib import messages

def index(request):
    context = {
        "variable1": "this is sent",
        "variable2": "welcome to website"
    }
    return render(request, 'index.html', context)

def about(request):
    return render(request, 'about.html')

def services(request):
    return render(request, 'services.html')

def contact(request):   # ✅ lowercase view name
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        desc = request.POST.get('desc')

        contact_obj = Contact(   # ✅ lowercase variable
            name=name,
            email=email,
            phone=phone,
            desc=desc,
            date=datetime.today()
        )
        contact_obj.save()
        messages.success(request, "Your Massage has been sent!")

        return redirect('contact')  # ✅ POST → Redirect

    return render(request, 'contact.html')

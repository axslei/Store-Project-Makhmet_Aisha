from django.shortcuts import render, HttpResponseRedirect
from users.models import User
from users.forms import UserLoginForms, UserRegistrationForm, UserProfileForm
from django.contrib import auth, messages
from django.urls import reverse
from storeProducts.models import Basket
from django.contrib.auth.decorators import login_required

# Create your views here.
def email(request):
    return render(request, "users/email_verification.html")

def login(request):
    if request.method == "POST":
        form = UserLoginForms(data=request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = auth.authenticate(username=username, password=password)
            if user:
                auth.login(request, user)
                return HttpResponseRedirect(reverse('storeProducts:main'))
        else:
            print(form.non_field_errors)
    else:
        form = UserLoginForms()
    context = {'form': form}
    return render(request, "users/login.html", context)
@login_required
def profile(request):
    if request.method == "POST":
        form = UserProfileForm(instance=request.user, data=request.POST, files= request.FILES)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse('users:profile'))
        else: 
            print(form.errors)
    else:
        form = UserProfileForm(instance=request.user)
        
    basket = Basket.objects.filter(user=request.user)
    
    total_sum = 0
    total_quantity = 0
    
    for item in basket:
        total_sum = total_sum + item.sum()
        total_quantity = total_quantity + item.quantity
    
    
    
    
    context={'title': 'Store - Профиль', 'form': form,
             'basket': basket, 'total_sum': total_sum, 'total_quantity': total_quantity}
    
    return render(request, "users/profile.html", context)
def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, {'Поздравляем! Вы успешно зашли!'})
            return HttpResponseRedirect(reverse('users:login'))
    else:
    
        form = UserRegistrationForm()
    context = {'form': form}
    
    return render(request, "users/register.html", context)

@login_required
def logout(request):
    auth.logout(request)
    return HttpResponseRedirect(reverse("storeProducts:main"))
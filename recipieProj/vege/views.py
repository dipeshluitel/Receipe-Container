from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Receipe
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required(login_url='/login/')
def receipes(request):
    # return HttpResponse("Hello")
    if request.method == "POST":
        data = request.POST

        receipe_name = data.get('receipe_name')
        receipe_description = data.get('receipe_description')
        receipe_image = request.FILES.get('receipe_image')

        Receipe.objects.create(
            receipe_image = receipe_image,
            receipe_description = receipe_description,
            receipe_name = receipe_name,
        )

        return redirect('/')
    queryset = Receipe.objects.all()

    if request.GET.get('search'):
        queryset = queryset.filter(receipe_name__icontains = request.GET.get('search'))

    context = {'receipes': queryset}
    return render(request, 'vege/receipes.html',context)

@login_required(login_url='/login/')
def delete_receipe(request,id):
    queryset = Receipe.objects.get(id=id)
    queryset.delete()
    return redirect('/')


@login_required(login_url='/login/')
def update_receipe(request,id):
    queryset = Receipe.objects.get(id=id)
    context = {'receipes':queryset}
    if request.method == "POST":
        data = request.POST

        receipe_name = data.get('receipe_name')
        receipe_description = data.get('receipe_description')
        receipe_image = request.FILES.get('receipe_image')

        queryset.receipe_name = receipe_name
        queryset.receipe_description = receipe_description
        if receipe_image:
            queryset.receipe_image = receipe_image
        queryset.save()

        return redirect('/')

    return render(request, 'vege/update_receipe.html',context)

def login_page(request):

    if request.method == "POST":
        info = request.POST
        username = info.get('username')
        password = info.get('password')

        if not User.objects.filter(username = username).exists():
            messages.error(request, 'Invalid Username')
            return redirect('/login/')
        
        user = authenticate(username = username, password = password)

        if user is None:
            messages.error(request, 'Invalid Password') 
            return redirect('/login/')
        
        else:
            login(request,user)
            return redirect('/')


    return render(request,'vege/login.html')

def register_page(request):
    if request.method == "POST":
        info = request.POST
        first_name = info.get('first_name')
        last_name = info.get('last_name')
        username = info.get('username')
        password = info.get('password')

        user = User.objects.filter(username = username)

        if user.exists():
            messages.info(request, "Username already exists")
            return redirect('/register/')
            

        user = User.objects.create(
            first_name = first_name,
            last_name = last_name,
            username = username,
        )
        user.set_password(password)
        user.save()
        messages.info(request, "Registered Successfully")
        return redirect('/register/')

    return render(request,'vege/register.html')


def logout_page(request):
    logout(request)
    return redirect('/login/')
    
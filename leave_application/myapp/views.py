from django.contrib import messages
from django.shortcuts import render,redirect
from django.http import HttpResponse
from datetime import datetime
from . models import* 
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout

# Create your views here.


def login_std(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(request,username=username,password=password)
        if user is None:
            messages.info(request,"no user exist,redirecting to registration")
            return redirect('register')
        if Staff.objects.filter(user=user).exists():
            status=Staff.objects.get(user=user).status
            if status=="approved":
                login(request,user)
                return redirect('view_std')
            else:
                messages.info(request,"waiting for approved")
                return redirect('login_std')
        else:
            login(request,user)
            return redirect('view_std')
    return render(request,'login_std.html')


def register(request):
    if request.method=='POST':
        name=request.POST.get('name')
        classname=request.POST.get('classname')
        username=request.POST.get('username')
        password=request.POST.get('password')
        re_password=request.POST.get('re_password')
        photo=request.FILES.get('photo')
        if User.objects.filter(username=username).exists():
            messages.info(request,"user already exists")
            return redirect('login_std')
        else:
            if password==re_password:
                user=User.objects.create_user(first_name=name,username=username,password=password)
                user.save()
                std=Student()
                std.user=user
                std.name=name
                std.classname=classname
                std.username=username
                std.password=password
                if photo:
                   std.photo=photo
                   
                std.save()
                return redirect('login_std')
            else:
                messages.info(request,"password mismathces,enter correctly")
                return redirect('register')
    return render(request,'register.html')


def home(request):
    return render(request,'home.html')


def view_std(request):
    if request.user.is_authenticated:
        if Student.objects.filter(user=request.user).exists():
            std=Student.objects.get(user=request.user)
            ltd=Todolist.objects.filter(student=std)
            la=Leave_application.objects.filter(student=std)
            return render(request,'view_std.html',{'data':ltd,'role':'student','dat':la})
        elif Staff.objects.filter(user=request.user).exists():
            stf=Staff.objects.filter(user=request.user)
            laa=Leave_application.objects.all()
            return render(request,'view_std.html',{'role':stf,'laa':laa})
        
        
        else:
            pass
    return render(request,'view_std.html')


def logout_std(request):
    logout(request)
    return redirect('home')



def add_task(request):
    if request.method=='POST':
        task=request.POST.get('task')
        due=request.POST.get('due')
        std=Student.objects.get(user=request.user)
        tdl=Todolist()
        tdl.student=std
        tdl.task=task
        tdl.due=due
        tdl.save()
        return redirect('view_std')
    return render(request,'add_task.html')


def task_delete(request,id):
    tdl=Todolist.objects.get(id=id)
    tdl.delete()
    return redirect('view_std')


def complete(request,id):
    tdl=Todolist.objects.get(id=id)
    tdl.completed='completed'
    tdl.save()
    return redirect('view_std')



def apply_laeve(request):
    return render(request,'apply_leave.html')


def apply_leave1(request):
    if request.method=='POST':
        date=request.POST.get('date')
        reason=request.POST.get('reason')
        std=Student.objects.get(user=request.user)
        la=Leave_application()
        la.student=std
        la.date=date
        la.reason=reason
        la.save()
        return redirect('view_std')
    return render(request,'apply_leave.html')



def staff_reg(request):
    return render(request,'staff_reg1.html')



def staff_reg1(request):
    if request.method=='POST':
        name=request.POST.get('name')
        username=request.POST.get('username')
        password=request.POST.get('password')
        re_password=request.POST.get('re_password')
        if User.objects.filter(username=username).exists():
            messages.info(request,"user already exist")
            return redirect('login_std')
        else:
            if password==re_password:
                user=User.objects.create_user(first_name=name,username=username,password=password)
                user.save()
                stf=Staff()
                stf.user=user
                stf.name=name
                stf.username=username
                stf.password=password
                stf.save()
                print("Staff saved:", stf.id)
                return redirect('login_std')
            else:
                messages.info(request,"password mismathces,enter correctly")
                return redirect('staff_reg1')

    return render(request,'staff_reg1.html')


def approve_leave(request,id):
    la=Leave_application.objects.get(id=id)
    la.approve='approved'
    la.save()
    return redirect('view_std')


def reject_leave(request,id):
    la=Leave_application.objects.get(id=id)
    la.approve='rejected'
    la.save()
    return redirect('view_std')



def profile(request, id):
    std = Student.objects.get(user=id)
    user = request.user

    if request.method == 'POST':
        name = request.POST.get('name')
        classname = request.POST.get('classname')
        username = request.POST.get('username')
        photo = request.FILES.get('photo')
 
        user.first_name = name
        user.username = username
        user.save()

    
        std.name = name
        std.classname = classname
        std.username = username
        if photo:
            std.photo = photo
        std.save()

        messages.success(request, "Profile updated successfully.")
        return redirect('view_std')

    return render(request, 'profile.html',{'std':std})
# def profile(request,id):
#     std=Student.objects.get(id=id)
#     user=request.user
#     if request.method=='POST':
#         name=request.POST.get('name')
#         classname=request.POST.get('classname')
#         username=request.POST.get('username')
#         password=request.POST.get('password')
#         photo=request.FILES.get('photo')
#         user.first_name=name
#         user.save()
#         std.user=user

#         std.name=name
#         std.classname=classname
#         std.username=username
#         std.password=password
#         if photo:
#             std.photo=photo
#         std.save()
#         return redirect('view_std')
#     return render(request,'profile.html',{'std':std})


# def staff_profile(request,id):
#     stf=Staff.objects.get(id=id)
#     if request.method=='POST':
#         name=request.POST.get('name')
#         username=request.POST.get('username')
#         password=request.POST.get('password')
#         stf.name=name
#         stf.username=username
#         stf.password=password
#         stf.save()
#         return redirect('view_std')
#     return render(request,'staff_profile.html',{'stf':stf})


    
def change_password(request,id):
    user=request.user
    std=Student.objects.get(id=id)
    if request.method=='POST':
        password=request.POST.get('password')
        user.set_password(password)
        user.save()
        std.user=user
        std.password=password
        std.save()
        return redirect('login_std')
    
    return render(request,'change_password.html',{'std':std})










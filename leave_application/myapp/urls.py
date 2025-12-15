from django.urls import path
from . import views
from django.urls import re_path




urlpatterns = [
    path('',views.home,name='home'),
    path('login_std/', views.login_std,name='login_std'),
    path('register/', views.register,name='register'),
    path('view_std/', views.view_std,name='view_std'),
    path('logout_std/', views.logout_std,name='logout_std'),
    path('add_task/', views.add_task,name='add_task'),
    path('task_delete<int:id>/', views.task_delete,name='task_delete'),
    path('complete<int:id>/', views.complete,name='complete'),
    path('apply_laeve/', views.apply_laeve,name='apply_laeve'),
    path('apply_leave1/', views.apply_leave1,name='apply_leave1'),
    path('staff_reg/', views.staff_reg,name='staff_reg'),
    path('staff_reg1/', views.staff_reg1,name='staff_reg1'),
    path('approve_leave<int:id>/', views.approve_leave,name='approve_leave'),
    path('reject_leave<int:id>/', views.reject_leave,name='reject_leave'),
    path('profile<int:id>/', views.profile,name='profile'),
    path('change_password<int:id>/', views.change_password,name='change_password'),
   
    
    

]
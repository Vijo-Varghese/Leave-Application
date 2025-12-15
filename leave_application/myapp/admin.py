from django.contrib import admin

# Register your models here.
from . models import*
admin.site.register(Student)
admin.site.register(Leave_application)
admin.site.register(Staff)
admin.site.register(Todolist)


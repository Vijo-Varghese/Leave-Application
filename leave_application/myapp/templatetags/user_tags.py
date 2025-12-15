from django import template
from myapp. models import Student,Staff
register=template.Library()
@register.filter
def is_student(user):
    return Student.objects.filter(user=user).exists()

@register.filter
def is_staff(user):
    return Staff.objects.filter(user=user).exists()
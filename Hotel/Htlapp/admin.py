from django.contrib import admin
from .models import Logins_Form,Room
# Register your models here.
class Login_admin(admin.ModelAdmin):
    list_display=['name','email','phone','password']
admin.site.register(Logins_Form,Login_admin)
admin.site.register(Room)
from django.contrib import admin

from .models import Login, StudentInfo

# Register your models here.


class LoginAdmin(admin.ModelAdmin):
    list_display = ('id','username', 'password')
    class Meta:
        model = Login
admin.site.register(Login, LoginAdmin)

class StudentInfoAdmin(admin.ModelAdmin):
    list_display = ('student_Id', 'first_name', 'last_name', 'username', 'email', 'mobile_number', 'class_enrolled', 'date_of_birth', 'enrollment_date')
    class Meta:
        model = StudentInfo
admin.site.register(StudentInfo, StudentInfoAdmin)
from django.contrib import admin
from .models import Department, News, ContactMessage, AdmissionApplication, StudentProfile, Assignment, ClassAssessment, GalleryImage
from .models import StaffProfile

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'head_of_department', 'created_at')
    search_fields = ('name', 'head_of_department')

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('title', 'published_at')
    search_fields = ('title',)

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at')
    search_fields = ('name', 'email', 'subject')

@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ('title', 'uploaded_at')
    search_fields = ('title',)

@admin.register(AdmissionApplication)
class AdmissionApplicationAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'course', 'submitted_at')
    search_fields = ('full_name', 'email', 'course')

@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "student_id")  

@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ('title', 'course', 'due_date', 'student')  
    search_fields = ('title', 'course', 'student__full_name')  

@admin.register(ClassAssessment)
class ClassAssessmentAdmin(admin.ModelAdmin):
    list_display = ("student", "course", "score", "remarks", "assessed_at")  

@admin.register(StaffProfile)
class StaffProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'is_super_staff')

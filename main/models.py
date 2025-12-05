from django.db import models
from django.contrib.auth.models import User
import uuid
import random

def generate_unique_id(model_class, prefix):
    last_obj = model_class.objects.all().order_by("id").last()
    if last_obj:
        last_id = getattr(last_obj, f"{model_class.__name__.lower()}_id").replace(prefix, "")
        new_id = int(last_id) + 1
    else:
        new_id = 1
    return f"{prefix}{new_id:04d}"

class Department(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    head_of_department = models.CharField(max_length=100, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class News(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='news_images/', blank=True, null=True)
    published_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-published_at']

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200) 
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.subject}"

class GalleryImage(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to="gallery/")
    description = models.TextField(blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class AdmissionApplication(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    course = models.CharField(max_length=100)
    message = models.TextField(blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.course}"


class StaffProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    staff_id = models.CharField(max_length=20, unique=True, blank=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, null=True, blank=True)
    position = models.CharField(max_length=100, null=True, blank=True)
    is_super_staff = models.BooleanField(default=False)

    @property
    def full_name(self):
        return f"{self.user.first_name} {self.user.last_name}"

    def save(self, *args, **kwargs):
        if not self.staff_id:
            self.staff_id = self.generate_staff_id()
        super().save(*args, **kwargs)

    def generate_staff_id(self):
        last_staff = StaffProfile.objects.all().order_by("id").last()
        if last_staff:
            last_id = last_staff.staff_id.replace("STF", "")
            new_id = int(last_id) + 1
        else:
            new_id = 1
        return f"STF{new_id:04d}"

    def __str__(self):
        return self.full_name


class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    student_id = models.CharField(max_length=20, unique=True, blank=True)
    department = models.ForeignKey('Department', on_delete=models.SET_NULL, null=True)
    level = models.CharField(max_length=10)

    @property
    def full_name(self):
        return f"{self.user.first_name} {self.user.last_name}"

    def save(self, *args, **kwargs):
        if not self.student_id:
            self.student_id = self.generate_student_id()
        super().save(*args, **kwargs)

    def generate_student_id(self):
        last_student = StudentProfile.objects.all().order_by("id").last()
        if last_student:
            last_id = last_student.student_id.replace("STD", "")
            new_id = int(last_id) + 1
        else:
            new_id = 1
        return f"STD{new_id:04d}"

    def __str__(self):
        return self.full_name
  


class Class(models.Model):
    name = models.CharField(max_length=50)
    students = models.ManyToManyField(StudentProfile)

    def __str__(self):
        return self.name


class Assignment(models.Model):
    title = models.CharField(max_length=100)
    course = models.CharField(max_length=100)
    description = models.TextField()
    due_date = models.DateField()
    # Link assignment to a student or a whole class
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, null=True, blank=True)
    assigned_class = models.ForeignKey(Class, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        target = self.student.full_name if self.student else self.assigned_class.name if self.assigned_class else "Unassigned"
        return f"{self.title} - {self.course} ({target})"


class ClassAssessment(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    course = models.CharField(max_length=100)
    score = models.DecimalField(max_digits=5, decimal_places=2)
    remarks = models.TextField()
    assessed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.full_name} - {self.course} - {self.score}"



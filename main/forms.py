from django import forms
from .models import ContactMessage
from .models import Assignment, AdmissionApplication, ClassAssessment
from django.contrib.auth.models import User
from .models import StudentProfile, StaffProfile
from .utils import generate_student_id

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Your Email'}),
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Subject'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Your Message', 'rows': 5}),
        }

class AdmissionForm(forms.ModelForm):
    class Meta:
        model = AdmissionApplication
        fields = ['full_name', 'email', 'phone', 'course', 'message']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'course': forms.TextInput(attrs={'class': 'form-control'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }


class AssignmentForm(forms.ModelForm):
    class Meta:
        model = Assignment
        fields = ['title', 'course', 'description', 'due_date', 'student']
        widgets = {
            'title': forms.TextInput(attrs={'class':'form-control'}),
            'course': forms.TextInput(attrs={'class':'form-control'}),
            'description': forms.Textarea(attrs={'class':'form-control','rows':3}),
            'due_date': forms.DateInput(attrs={'class':'form-control','type':'date'}),
            'student': forms.Select(attrs={'class':'form-control'}),
        }

class AssessmentForm(forms.ModelForm):
    class Meta:
        model = ClassAssessment
        fields = ['student', 'course', 'score', 'remarks']
        widgets = {
            'student': forms.Select(attrs={'class':'form-control'}),
            'course': forms.TextInput(attrs={'class':'form-control'}),
            'score': forms.NumberInput(attrs={'class':'form-control'}),
            'remarks': forms.Textarea(attrs={'class':'form-control', 'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        department = kwargs.pop('department', None)  # receive department from view
        super().__init__(*args, **kwargs)
        if department:
            self.fields['student'].queryset = StudentProfile.objects.filter(department=department)
        else:
            self.fields['student'].queryset = StudentProfile.objects.all()
        self.fields['student'].empty_label = "---------"


class StudentRegistrationForm(forms.Form):
    full_name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control'}))
    username = forms.CharField(max_length=50, required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    department = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))

    def save(self):
        full_name = self.cleaned_data['full_name']
        username = self.cleaned_data['username']
        department = self.cleaned_data['department']

        # If username not provided, generate from name
        if username.strip() == "":
            username = full_name.replace(" ", "").lower()

        # Auto-generate password
        password = "student123"

        # Create Django user
        user = User.objects.create_user(
            username=username,
            password=password,
            first_name=full_name.split(" ")[0],
            last_name=" ".join(full_name.split(" ")[1:]),
            is_staff=False
        )

        # Create student ID
        student_id = generate_student_id()

        # Create profile
        StudentProfile.objects.create(
            user=user,
            student_id=student_id,
            full_name=full_name,
            department=department
        )

        return user, student_id, password
    
class StaffRegistrationForm(forms.ModelForm):
    username = forms.CharField(max_length=50)
    password = forms.CharField(widget=forms.PasswordInput)
    email = forms.EmailField()

    class Meta:
        model = StaffProfile
        fields = ['is_super_staff']

class StudentRegistrationForm(forms.ModelForm):
    username = forms.CharField(max_length=50)
    password = forms.CharField(widget=forms.PasswordInput)
    email = forms.EmailField()

    class Meta:
        model = StudentProfile
        fields = ['department', 'level']
        widgets = {
            'department': forms.Select(),  # dropdown menu
        }


class StaffLoginForm(forms.Form):
    username = forms.CharField(max_length=50)
    password = forms.CharField(widget=forms.PasswordInput)     

class StudentLoginForm(forms.Form):
    username = forms.CharField(max_length=50)
    student_id = forms.CharField(max_length=20)

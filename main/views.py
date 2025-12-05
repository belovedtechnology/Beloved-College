from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from .models import Department, News, ContactMessage
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from .forms import ContactForm, AdmissionForm, AssessmentForm, StudentRegistrationForm, AssignmentForm
from .models import GalleryImage, Assignment, StudentProfile, ClassAssessment
from django.core.mail import send_mail, BadHeaderError
from django.conf import settings
from .decorators import student_required, staff_required
from django.contrib.auth.decorators import login_required
from .forms import StaffRegistrationForm, StudentRegistrationForm
from .models import StaffProfile, StudentProfile
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponse
from .forms import StaffLoginForm, StudentLoginForm
from django.contrib.auth.models import User

# STAFF LOGIN
def staff_login(request):
    form = StaffLoginForm()
    
    if request.method == "POST":
        form = StaffLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]

            user = authenticate(request, username=username, password=password)

            if user is not None:
                # Check if this user is a staff
                if hasattr(user, "staffprofile"):
                    login(request, user)
                    return redirect("staff_dashboard")
                else:
                    form.add_error(None, "You are not registered as staff.")

            else:
                form.add_error(None, "Incorrect username or password.")

    return render(request, "main/staff_login.html", {"form": form})

def student_login(request):
    form = StudentLoginForm()  

    if request.method == 'POST':
        form = StudentLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            student_id = form.cleaned_data['student_id']

            try:
                # 1. Look up the User object by username
                user = User.objects.get(username=username)
                
                # 2. Verify the Student ID against the StudentProfile associated with that User
                #    We use filter() or get() to perform the secondary check
                student_profile = StudentProfile.objects.get(user=user, student_id=student_id)
                
                # 3. If both lookups succeed, the credentials are valid. Log the user in.
                login(request, user)
                return redirect('student_dashboard')
            
            except (User.DoesNotExist, StudentProfile.DoesNotExist):
                # If either the User is not found OR the StudentProfile/ID combo is incorrect
                form.add_error(None, "Incorrect username or student ID.")
            
    return render(request, 'main/student_login.html', {'form': form})

@login_required
def staff_logout(request):
    logout(request)
    return redirect('staff_login')

@login_required
def student_logout(request):
    logout(request)
    return redirect('student_login')

# Super staff registers new staff
def register_staff(request):
    if not request.user.is_authenticated or not hasattr(request.user, 'staffprofile') or not request.user.staffprofile.is_super_staff:
        return redirect('staff_login')

    if request.method == 'POST':
        form = StaffRegistrationForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            email = form.cleaned_data['email']
            is_super_staff = form.cleaned_data['is_super_staff']

            user = User.objects.create_user(username=username, password=password, email=email)
            StaffProfile.objects.create(user=user, is_super_staff=is_super_staff)

            return redirect('staff_dashboard')

    else:
        form = StaffRegistrationForm()
    return render(request, 'main/register_staff.html', {'form': form})


# Super staff registers new student
def register_student(request):
    if not request.user.is_authenticated or not hasattr(request.user, 'staffprofile') or not request.user.staffprofile.is_super_staff:
        return redirect('staff_login')

    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            email = form.cleaned_data['email']
            department = form.cleaned_data['department']
            level = form.cleaned_data['level']

            user = User.objects.create_user(username=username, password=password, email=email)
            StudentProfile.objects.create(user=user, department=department, level=level)

            return redirect('staff_dashboard')
    else:
        form = StudentRegistrationForm()
    return render(request, 'main/register_student.html', {'form': form})



@login_required
def dashboard(request):
    user = request.user
    if user.is_staff:
        # Staff sees assignments they posted
        assignments = Assignment.objects.filter(posted_by=user)
        return render(request, 'main/staff_dashboard.html', {'assignments': assignments})
    else:
        # Student sees assignments for their course
        profile = StudentProfile.objects.get(user=user)
        assignments = Assignment.objects.filter(course=profile.course)
        assessments = ClassAssessment.objects.filter(student=profile)
        return render(request, 'main/student_dashboard.html', {'assignments': assignments, 'assessments': assessments})

@login_required
def add_assessment(request):
    if not request.user.is_staff:
        return HttpResponse("Unauthorized", status=403)

    if request.method == "POST":
        form = AssessmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Assessment Added Successfully!")
            return redirect("add_assessment")
    else:
        form = AssessmentForm()

    return render(request, "main/add_assessment.html", {"form": form})

@login_required
def student_dashboard(request):
    try:
        profile = StudentProfile.objects.get(user=request.user)
    except StudentProfile.DoesNotExist:
        return HttpResponse("Not a student account")

    # Only assignments for this student
    assignments = Assignment.objects.filter(student=profile)

    # Only assessments for this student
    assessments = ClassAssessment.objects.filter(student=profile)

    return render(request, "main/student_dashboard.html", {
        "profile": profile,
        "assignments": assignments,
        "assessments": assessments,
    })


@student_required
def student_dashboard(request):
    return render(request, 'student/dashboard.html')

@student_required
def student_assignments(request):
    assignments = Assignment.objects.filter()
    return render(request, 'student/assignments.html', {'assignments': assignments})

@student_required
def student_assessments(request):
    # Get the StudentProfile linked to the logged-in user
    student_profile = request.user.studentprofile

    # Filter assessments for this student
    assessments = ClassAssessment.objects.filter(student=student_profile)

    return render(request, 'student/assessments.html', {'assessments': assessments})

"""
def student_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user is not None:
            try:
                StudentProfile.objects.get(user=user)
            except StudentProfile.DoesNotExist:
                messages.error(request, "This is not a student account.")
                return redirect("student_login")

            login(request, user)
            return redirect("student_dashboard")

        messages.error(request, "Invalid login details.")

    return render(request, "main/student_login.html")
"""

@staff_required
def staff_dashboard(request):
    return render(request, 'staff/dashboard.html')

def post_assignment(request):
    msg = ""
    if request.method == "POST":
        form = AssignmentForm(request.POST)
        if form.is_valid():
            form.save()
            msg = "Assignment posted successfully!"
    else:
        form = AssignmentForm()

    return render(request, "main/post_assignment.html", {
        "form": form,
        "msg": msg
    })

@staff_required
def post_assessment(request):
    msg = ""
    # Get staff department
    department = None
    if hasattr(request.user, 'staffprofile'):
        department = request.user.staffprofile.department

    if request.method == "POST":
        form = AssessmentForm(request.POST, department=department)  # pass department
        if form.is_valid():
            form.save()
            msg = "Assessment posted successfully!"
    else:
        form = AssessmentForm(department=department)  # pass department

    return render(request, "main/post_assessment.html", {
        "form": form,
        "msg": msg
    })


@staff_required
def add_assignment(request):
    if request.method == 'POST':
        form = AssignmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('assignment_list')
    else:
        form = AssignmentForm()
    return render(request, 'staff/add_assignment.html', {'form': form})


@staff_required
def assignment_list(request):
    assignments = Assignment.objects.all()
    return render(request, 'staff/assignment_list.html', {'assignments': assignments})


@staff_required
def add_assessment(request):
    if request.method == 'POST':
        form = AssessmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('assessment_list')
    else:
        form = AssessmentForm()
    return render(request, 'staff/add_assessment.html', {'form': form})


@staff_required
def assessment_list(request):
    assessments = ClassAssessment.objects.all()
    return render(request, 'staff/assessment_list.html', {'assessments': assessments})

"""
def staff_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:
            login(request, user)
            return redirect("staff_dashboard")

        messages.error(request, "Invalid staff login.")

    return render(request, "main/staff_login.html")
"""
    
@login_required
def staff_dashboard(request):
    if not request.user.is_staff:
        return HttpResponse("Unauthorized", status=403)

    assignments = Assignment.objects.all().order_by('-due_date')
    students = StudentProfile.objects.all()
    assessments = ClassAssessment.objects.all()

    return render(request, "main/staff_dashboard.html", {
        "assignments": assignments,
        "students": students,
        "assessments": assessments,
    })

@staff_required
def register_student(request):
    msg = ""
    student_info = None

    if request.method == "POST":
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            user, student_id, password = form.save()
            student_info = {
                "username": user.username,
                "student_id": student_id,
                "password": password
            }
            msg = "Student registered successfully!"
    else:
        form = StudentRegistrationForm()

    return render(request, 'staff/register_student.html', {
        'form': form,
        'msg': msg,
        'student_info': student_info
    })

def index(request):
    latest_news = News.objects.all().order_by('-published_at')[:3]
    return render(request, "main/home.html", {
        "latest_news": latest_news
    })

@login_required
def register_student(request):
    if not request.user.is_staff:
        return HttpResponse("Unauthorized", status=403)

    if request.method == "POST":
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Student registered successfully!")
            return redirect("register_student")
    else:
        form = StudentRegistrationForm()

    return render(request, "main/register_student.html", {"form": form})

def student_logout(request):
    logout(request)
    return redirect('login')  # or another page

def home(request):
    latest_news = News.objects.all().order_by('-published_at')[:3]
    context = {
        "latest_news": latest_news
    }
    return render(request, "main/home.html", context)

def departments(request):
    all_departments = Department.objects.all()
    return render(request, "main/departments.html", {
        "departments": all_departments
    })

def news(request):
    all_news = News.objects.all().order_by('-published_at')
    return render(request, "main/news.html", {
        "news": all_news
    })

def news_detail(request, pk):
    news = get_object_or_404(News, pk=pk)
    return render(request, "main/news_detail.html", {"news": news})

def about(request):
    return render(request, "main/about.html")

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            message = form.save()  # saves to DB
            try:
                send_mail(
                    subject=f"New Contact Message from {message.name}",
                    message=f"Email: {message.email}\nSubject: {message.subject}\nMessage:\n{message.message}",
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=['vickoboy104@gmail.com'],
                    fail_silently=False,
                )
                messages.success(request, "Your message has been sent successfully!")
            except Exception as e:
                messages.warning(request, f"Saved to database but email could not be sent: {e}")
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'main/contact.html', {'form': form})

def admission(request):
    if request.method == 'POST':
        form = AdmissionForm(request.POST)
        if form.is_valid():
            # 1. Save the application to the database (GOOD)
            application = form.save()  
            
            # 2. Prepare and send the email notification
            try:
                send_mail(
                    # Subject: New Admission Application from [Full Name]
                    subject=f"NEW APPLICATION: {application.full_name} for {application.course}",
                    
                    # Message Body
                    message=(
                        f"A new admission application has been submitted.\n\n"
                        f"Applicant Name: {application.full_name}\n"
                        f"Course Applied: {application.course}\n"
                        f"Email: {application.email}\n"
                        f"Phone: {application.phone}\n"
                        f"Message:\n{application.message}"
                    ),
                    
                    # Sender/Recipient Configuration
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    # Ensure this is your viewable email address
                    recipient_list=['vickoboy104@gmail.com'], 
                    fail_silently=False,
                )
                messages.success(request, "Your application has been submitted successfully! We will contact you soon.")
            
            # 3. Handle potential errors if the email server fails
            except BadHeaderError:
                messages.error(request, "Application saved, but email notification failed (Invalid header).")
            except Exception as e:
                # Catch general errors (e.g., mail server connection failure)
                messages.warning(request, f"Application saved, but email could not be sent. Error: {e}")
                
            return redirect('admission')
    else:
        form = AdmissionForm()
    return render(request, 'main/admission.html', {'form': form})

def gallery(request):
    images = GalleryImage.objects.all().order_by('-uploaded_at')
    return render(request, "main/gallery.html", {"images": images})

def assessment(request):
    if request.method == 'POST':
        form = AssessmentForm(request.POST)
        if form.is_valid():
            form.save()
            send_mail(
                f"New Admission Application from {application.full_name}",
                f"Name: {application.full_name}\nCourse: {application.course}\nEmail: {application.email}\nPhone: {application.phone}\nMessage: {application.message}",
                settings.DEFAULT_FROM_EMAIL,
                ['vickoboy104@gmail.com'],  # your Gmail
                fail_silently=False,
            )
            return redirect('assessment')
    else:
        form = AssessmentForm()
    return render(request, 'main/assessment.html', {'form': form})

@login_required
def register_staff(request):

    # Ensure the logged-in user has a staff profile
    if not hasattr(request.user, 'staffprofile'):
        return HttpResponse("You do not have permission.")

    # Ensure the user is a super staff
    if not request.user.staffprofile.is_super_staff:
        return HttpResponse("You are not allowed to register staff.")

    if request.method == "POST":
        form = StaffRegistrationForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = User.objects.create_user(username=username, password=password)
            staff = form.save(commit=False)
            staff.user = user
            staff.save()

            return redirect('staff_dashboard')
    else:
        form = StaffRegistrationForm()

    return render(request, "main/register_staff.html", {"form": form})

@login_required
def register_student(request):

    # Ensure the logged-in user has a staff profile
    if not hasattr(request.user, 'staffprofile'):
        return HttpResponse("You do not have permission.")

    # Ensure the user is a super staff
    if not request.user.staffprofile.is_super_staff:
        return HttpResponse("Not allowed.")

    if request.method == "POST":
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = User.objects.create_user(username=username, password=password)
            student = form.save(commit=False)
            student.user = user
            student.save()

            return redirect('staff_dashboard')
    else:
        form = StudentRegistrationForm()

    return render(request, "main/register_student.html", {"form": form})

@login_required
def view_all_students(request):
    # Check if user is Super Staff
    if not hasattr(request.user, 'staffprofile') or not request.user.staffprofile.is_super_staff:
        return HttpResponse("Unauthorized access.", status=403)

    # Retrieve all student profiles
    students = StudentProfile.objects.all().select_related('user', 'department').order_by('student_id')
    
    return render(request, 'main/staff/view_students.html', {'students': students})

@login_required
def view_all_staff(request):
    # Check if user is Super Staff
    if not hasattr(request.user, 'staffprofile') or not request.user.staffprofile.is_super_staff:
        return HttpResponse("Unauthorized access.", status=403)

    # Retrieve all staff profiles
    staff_members = StaffProfile.objects.all().select_related('user', 'department').order_by('staff_id')
    
    return render(request, 'main/staff/view_staff.html', {'staff_members': staff_members})    

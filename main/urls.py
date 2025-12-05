from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.index, name='index'),  # homepage
    path('about/', views.about, name='about'),
    path('departments/', views.departments, name='departments'),
    path('news/', views.news, name='news'),
    path('news/<int:pk>/', views.news_detail, name='news_detail'),
    path('contact/', views.contact, name='contact'),
    path('gallery/', views.gallery, name='gallery'),
    path('admission/', views.admission, name='admission'),
    path('assessment/', views.assessment, name='assessment'),
    path('login/', auth_views.LoginView.as_view(template_name='main/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),  # staff or student dashboard
    path("add-assessment/", views.add_assessment, name="add_assessment"),
    path("student/dashboard/", views.student_dashboard, name="student_dashboard"),
    path("login/student/", views.student_login, name="student_login"),
    path("login/staff/", views.staff_login, name="staff_login"),
    path("staff/dashboard/", views.staff_dashboard, name="staff_dashboard"),
    path("student/dashboard/", views.student_dashboard, name="student_dashboard"),
    path("staff/register-student/", views.register_student, name="register_student"),
    # ------------------------ STUDENT AUTH ------------------------
    path('student/login/', views.student_login, name='student_login'),
    path('student/dashboard/', views.student_dashboard, name='student_dashboard'),

    # student viewing assignments & assessments
    path('student/assignments/', views.student_assignments, name='student_assignments'),
    path('student/assessments/', views.student_assessments, name='student_assessments'),

    # ------------------------ STAFF AUTH ------------------------
    path('staff/login/', views.staff_login, name='staff_login'),
    path('staff/dashboard/', views.staff_dashboard, name='staff_dashboard'),

    # staff assignment posting
    path('staff/assignments/add/', views.add_assignment, name='add_assignment'),
    path('staff/assignments/', views.assignment_list, name='assignment_list'),

    # staff assessments posting
    path('staff/assessments/add/', views.add_assessment, name='add_assessment'),
    path('staff/assessments/', views.assessment_list, name='assessment_list'),

    # staff registering students
    path('staff/register-student/', views.register_student, name='register_student'),

    path("student/dashboard/", views.student_dashboard, name="student_dashboard"),
    
    path("staff/dashboard/", views.staff_dashboard, name="staff_dashboard"),
    path("staff/post-assignment/", views.post_assignment, name="post_assignment"),
    path("staff/post-assessment/", views.post_assessment, name="post_assessment"),

    path("register/staff/", views.register_staff, name="register_staff"),
    path("register/student/", views.register_student, name="register_student"),
    path('register-staff/', views.register_staff, name='register_staff'),
    path('register-student/', views.register_student, name='register_student'),
    path('staff/students/', views.view_all_students, name='view_all_students'),
    path('staff/staff-members/', views.view_all_staff, name='view_all_staff'),
   
    # Staff login/logout
    path('staff/login/', views.staff_login, name='staff_login'),
    path('staff/logout/', views.staff_logout, name='staff_logout'),

    # Student login/logout
    path('student/login/', views.student_login, name='student_login'),
    path('student/logout/', views.student_logout, name='student_logout'),

]

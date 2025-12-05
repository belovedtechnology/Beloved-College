from django.http import HttpResponse
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from functools import wraps

def student_required(view_func):
    @wraps(view_func)
    @login_required(login_url='/student/login/')
    def wrapper(request, *args, **kwargs):
        if request.user.is_staff:
            return redirect('/staff/dashboard/')
        return view_func(request, *args, **kwargs)
    return wrapper


def staff_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_staff:
            return HttpResponse("You are not authorized to view this page")
        return view_func(request, *args, **kwargs)
    return wrapper

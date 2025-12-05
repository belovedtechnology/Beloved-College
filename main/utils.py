from .models import StudentProfile

def generate_student_id():
    last_student = StudentProfile.objects.order_by('id').last()
    if not last_student:
        return "STD-2025-001"
    student_num = int(last_student.student_id.split('-')[-1]) + 1
    return f"STD-2025-{student_num:03d}"

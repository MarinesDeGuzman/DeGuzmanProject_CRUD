from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Student

# List all students
class StudentListView(ListView):
    model = Student
    template_name = 'students/student_list.html'
    context_object_name = 'students'

# View a single student
class StudentDetailView(DetailView):
    model = Student
    template_name = 'students/student_detail.html'
    context_object_name = 'student'

# Add a new student
class StudentCreateView(CreateView):
    model = Student
    template_name = 'students/student_form.html'
    fields = ['first_name', 'last_name', 'email', 'course', 'year_level']
    success_url = reverse_lazy('student_list')

# Edit a student
class StudentUpdateView(UpdateView):
    model = Student
    template_name = 'students/student_form.html'
    fields = ['first_name', 'last_name', 'course', 'year_level']
    success_url = reverse_lazy('student_list')

# Delete a student
class StudentDeleteView(DeleteView):
    model = Student
    template_name = 'students/student_confirm_delete.html'
    success_url = reverse_lazy('student_list')


from django.shortcuts import render
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils.decorators import method_decorator
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .models import Student, Course, Department, Enrollment
from .forms import StudentForm, EnrollmentForm

@login_required
def dashboard(request):
    ctx = {
        'student_count': Student.objects.count(),
        'course_count': Course.objects.count(),
        'department_count': Department.objects.count(),
        'enrollment_count': Enrollment.objects.count(),
    }
    return render(request, 'core/dashboard.html', ctx)

@method_decorator(login_required, name='dispatch')
class StudentListView(ListView):
    model = Student
    paginate_by = 10

@method_decorator(login_required, name='dispatch')
class StudentDetailView(DetailView):
    model = Student

@method_decorator(login_required, name='dispatch')
class StudentCreateView(CreateView):
    model = Student
    form_class = StudentForm
    success_url = reverse_lazy('student_list')

    def form_valid(self, form):
        obj = form.save(commit=False)
        obj.created_by = self.request.user
        obj.save()
        messages.success(self.request, 'Student created successfully.')
        return super().form_valid(form)

@method_decorator(login_required, name='dispatch')
class StudentUpdateView(UpdateView):
    model = Student
    form_class = StudentForm
    success_url = reverse_lazy('student_list')

    def form_valid(self, form):
        messages.success(self.request, 'Student updated successfully.')
        return super().form_valid(form)

@method_decorator(login_required, name='dispatch')
class StudentDeleteView(DeleteView):
    model = Student
    success_url = reverse_lazy('student_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Student deleted successfully.')
        return super().delete(request, *args, **kwargs)

# Courses
@method_decorator(login_required, name='dispatch')
class CourseListView(ListView):
    model = Course
    paginate_by = 10

@method_decorator(login_required, name='dispatch')
class CourseCreateView(CreateView):
    model = Course
    fields = ['code','title','department','credits']
    success_url = reverse_lazy('course_list')

    def form_valid(self, form):
        messages.success(self.request, 'Course created successfully.')
        return super().form_valid(form)

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['department'].queryset = Department.objects.order_by('name')
        form.fields['department'].empty_label = '— Select Department —'
        return form

@method_decorator(login_required, name='dispatch')
class CourseUpdateView(UpdateView):
    model = Course
    fields = ['code','title','department','credits']
    success_url = reverse_lazy('course_list')

    def form_valid(self, form):
        messages.success(self.request, 'Course updated successfully.')
        return super().form_valid(form)

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['department'].queryset = Department.objects.order_by('name')
        form.fields['department'].empty_label = '— Select Department —'
        return form

@method_decorator(login_required, name='dispatch')
class CourseDeleteView(DeleteView):
    model = Course
    success_url = reverse_lazy('course_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Course deleted successfully.')
        return super().delete(request, *args, **kwargs)

# Departments
@method_decorator(login_required, name='dispatch')
class DepartmentListView(ListView):
    model = Department
    paginate_by = 10

@method_decorator(login_required, name='dispatch')
class DepartmentCreateView(CreateView):
    model = Department
    fields = ['name','description']
    success_url = reverse_lazy('department_list')

    def form_valid(self, form):
        messages.success(self.request, 'Department created successfully.')
        return super().form_valid(form)

@method_decorator(login_required, name='dispatch')
class DepartmentUpdateView(UpdateView):
    model = Department
    fields = ['name','description']
    success_url = reverse_lazy('department_list')

    def form_valid(self, form):
        messages.success(self.request, 'Department updated successfully.')
        return super().form_valid(form)

@method_decorator(login_required, name='dispatch')
class DepartmentDeleteView(DeleteView):
    model = Department
    success_url = reverse_lazy('department_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Department deleted successfully.')
        return super().delete(request, *args, **kwargs)

# Enrollments
@method_decorator(login_required, name='dispatch')
class EnrollmentListView(ListView):
    model = Enrollment
    paginate_by = 10

@method_decorator(login_required, name='dispatch')
class EnrollmentCreateView(CreateView):
    model = Enrollment
    form_class = EnrollmentForm
    success_url = reverse_lazy('enrollment_list')

    def form_valid(self, form):
        messages.success(self.request, 'Enrollment created successfully.')
        return super().form_valid(form)

@method_decorator(login_required, name='dispatch')
class EnrollmentDeleteView(DeleteView):
    model = Enrollment
    success_url = reverse_lazy('enrollment_list')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Enrollment deleted successfully.')
        return super().delete(request, *args, **kwargs)

@method_decorator(login_required, name='dispatch')
class EnrollmentUpdateView(UpdateView):
    model = Enrollment
    form_class = EnrollmentForm
    success_url = reverse_lazy('enrollment_list')

    def form_valid(self, form):
        messages.success(self.request, 'Enrollment updated successfully.')
        return super().form_valid(form)

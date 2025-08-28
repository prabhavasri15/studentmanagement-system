from django import forms
from .models import Student, Department, Course, Enrollment

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            'roll_no','first_name','last_name','email','department','date_of_birth','address'
        ]
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'})
        }
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Order departments alphabetically and add an empty label
        if 'department' in self.fields:
            self.fields['department'].queryset = Department.objects.order_by('name')
            self.fields['department'].empty_label = '— Select Department —'

class EnrollmentForm(forms.ModelForm):
    class Meta:
        model = Enrollment
        fields = ['student','course','semester','year','grade']

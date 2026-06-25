from django import forms

from .models import Course


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ["title", "description"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control", "placeholder": "Course nomi"}),
            "description": forms.Textarea(
                attrs={"class": "form-control", "placeholder": "Course tavsifi", "rows": 4}
            ),
        }

from django import forms as fs

from courses.models import Course


class CourseEnrollForm(fs.Form):
    course = fs.ModelChoiceField(queryset=Course.objects.all(),
                                 widget=fs.HiddenInput)

from django import forms

COURSE_CHOICES = [
    ('asp-xml', 'ASP-XML'),
    ('dotnet', 'DotNET'),
    ('javapro', 'JavaPro'),
    ('unix', 'Unix'),
    ('c', 'C'),
    ('cpp', 'C++'),
]

class FeedbackForm(forms.Form):
    name = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your name'})
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter your email'})
    )
    course = forms.ChoiceField(
        choices=COURSE_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control', 'size': '6'}),
        required=True
    )
    comments = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Enter your comments'})
    )

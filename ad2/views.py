from django.shortcuts import render
from .forms import FeedbackForm

# Create your views here.

def feedback_form(request):
    submitted = False
    message = ''
    
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            course = form.cleaned_data['course']
            course_name = dict(form.fields['course'].choices)[course]
            comments = form.cleaned_data['comments']
            
            submitted = True
            message = f"Thank you {name}! Your feedback for {course_name} course has been submitted successfully."
            form = FeedbackForm()
    else:
        form = FeedbackForm()
    
    context = {
        'form': form,
        'submitted': submitted,
        'message': message,
    }
    return render(request, 'ad2/feedback.html', context)
from django.shortcuts import render, redirect
from .forms import CGPAForm

# Create your views here.

def page1(request):
    if request.method == 'POST':
        form = CGPAForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            total_marks = form.cleaned_data['total_marks']
            cgpa = total_marks / 50
            
            # Store in session
            request.session['name'] = name
            request.session['total_marks'] = total_marks
            request.session['cgpa'] = round(cgpa, 2)
            
            return redirect('page2')
    else:
        form = CGPAForm()
    
    return render(request, 'q3/page1.html', {'form': form})

def page2(request):
    name = request.session.get('name', '')
    total_marks = request.session.get('total_marks', 0)
    cgpa = request.session.get('cgpa', 0)
    
    context = {
        'name': name,
        'total_marks': total_marks,
        'cgpa': cgpa,
    }
    return render(request, 'q3/page2.html', context)
from django.shortcuts import render
from .forms import VoteForm
from .models import Vote

# Create your views here.

def vote(request):
    voted = False
    percentages = {}
    vote_obj = Vote.get_votes()

    if request.method == 'POST':
        form = VoteForm(request.POST)
        if form.is_valid():
            choice = form.cleaned_data['choice']
            if choice == 'good':
                vote_obj.good += 1
            elif choice == 'satisfactory':
                vote_obj.satisfactory += 1
            elif choice == 'bad':
                vote_obj.bad += 1
            vote_obj.save()
            voted = True
            percentages = vote_obj.get_percentages()
    else:
        form = VoteForm()

    context = {
        'form': form,
        'voted': voted,
        'percentages': percentages,
        'vote_obj': vote_obj,
    }
    return render(request, 'q2/vote.html', context)

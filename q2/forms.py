from django import forms

VOTE_CHOICES = [
    ('good', 'Good'),
    ('satisfactory', 'Satisfactory'),
    ('bad', 'Bad'),
]

class VoteForm(forms.Form):
    choice = forms.ChoiceField(
        choices=VOTE_CHOICES,
        widget=forms.RadioSelect(attrs={'class': 'vote-radio'}),
        required=True
    )

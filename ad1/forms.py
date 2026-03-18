from django import forms

BRAND_CHOICES = [
    ('hp', 'HP'),
    ('nokia', 'Nokia'),
    ('samsung', 'Samsung'),
    ('motorola', 'Motorola'),
    ('apple', 'Apple'),
]

ITEM_CHOICES = [
    ('mobile', 'Mobile'),
    ('laptop', 'Laptop'),
]

# Prices for each brand and item type
PRICES = {
    'hp': {'mobile': 15000, 'laptop': 45000},
    'nokia': {'mobile': 12000, 'laptop': 35000},
    'samsung': {'mobile': 20000, 'laptop': 55000},
    'motorola': {'mobile': 18000, 'laptop': 40000},
    'apple': {'mobile': 80000, 'laptop': 120000},
}

class BillForm(forms.Form):
    brand = forms.ChoiceField(
        choices=BRAND_CHOICES,
        widget=forms.RadioSelect(attrs={'class': 'brand-radio'}),
        required=True
    )
    items = forms.MultipleChoiceField(
        choices=ITEM_CHOICES,
        widget=forms.CheckboxSelectMultiple(attrs={'class': 'item-checkbox'}),
        required=True
    )
    quantity = forms.IntegerField(
        min_value=1,
        required=True,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter quantity'})
    )

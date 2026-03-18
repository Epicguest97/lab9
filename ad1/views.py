from django.shortcuts import render, redirect
from .forms import BillForm, PRICES

# Create your views here.

def order_page(request):
    if request.method == 'POST':
        form = BillForm(request.POST)
        if form.is_valid():
            brand = form.cleaned_data['brand']
            items = form.cleaned_data['items']
            quantity = form.cleaned_data['quantity']
            
            # Calculate bill
            bill_items = []
            total_amount = 0
            
            brand_name = dict(form.fields['brand'].choices)[brand]
            
            for item in items:
                item_name = dict(form.fields['items'].choices)[item]
                price = PRICES[brand][item]
                item_total = price * quantity
                total_amount += item_total
                bill_items.append({
                    'brand': brand_name,
                    'item': item_name,
                    'price': price,
                    'quantity': quantity,
                    'item_total': item_total,
                })
            
            # Store in session
            request.session['bill_items'] = bill_items
            request.session['total_amount'] = total_amount
            
            return redirect('bill_page')
    else:
        form = BillForm()
    
    return render(request, 'ad1/order.html', {'form': form})

def bill_page(request):
    bill_items = request.session.get('bill_items', [])
    total_amount = request.session.get('total_amount', 0)
    
    context = {
        'bill_items': bill_items,
        'total_amount': total_amount,
    }
    return render(request, 'ad1/bill.html', context)
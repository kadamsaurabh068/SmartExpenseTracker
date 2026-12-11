
from django.db.models import Q
from django.db.models.functions import TruncMonth
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.utils import timezone

from .models import Expense, Budget
from .forms import ExpenseForm, BudgetForm
import pandas as pd
from django.http import HttpResponse



@login_required
def dashboard(request):
    today = timezone.localdate()

    expenses = Expense.objects.filter(
        user=request.user
    ).order_by('-date')

    search = request.GET.get('search', '')
    category = request.GET.get('category', '')

    if search:
            expenses = expenses.filter(
                Q(title__icontains=search) |
                Q(description__icontains=search)
            )

    if category:
            expenses = expenses.filter(category=category)

    category_totals = expenses.values(
            'category'
        ).annotate(
            total=Sum('amount')
        ).order_by('-total')

    total = expenses.aggregate(
        total=Sum('amount')
    )['total'] or 0

    today_total = expenses.filter(
        date=today
    ).aggregate(
        total=Sum('amount')
    )['total'] or 0

    monthly_total = expenses.filter(
        date__year=today.year,
        date__month=today.month
    ).aggregate(
        total=Sum('amount')
    )['total'] or 0

    budget = Budget.objects.filter(
        user=request.user,
        month=today.month,
        year=today.year
    ).first()

    monthly_budget = budget.monthly_limit if budget else 0

    remaining_budget = monthly_budget - monthly_total

    budget_percentage = (
        (monthly_total / monthly_budget) * 100
        if monthly_budget > 0 else 0
    )

    if budget_percentage >= 100:
        budget_alert = 'exceeded'
        budget_progress_color = '#dc3545'
        budget_progress_width = 100

    elif budget_percentage >= 80:
        budget_alert = 'warning'
        budget_progress_color = '#f0ad4e'
        budget_progress_width = budget_percentage

    else:
        budget_alert = 'normal'
        budget_progress_color = '#198754'
        budget_progress_width = budget_percentage

    
    category_labels = [
        item['category'] for item in category_totals
    ]

    category_amounts = [
        float(item['total']) for item in category_totals
    ]
    monthly_totals = (
            Expense.objects.filter(user=request.user)
            .annotate(month=TruncMonth('date'))
            .values('month')
            .annotate(total=Sum('amount'))
            .order_by('month')
        )

    monthly_labels = [
            item['month'].strftime('%b %Y')
            for item in monthly_totals
        ]

    monthly_amounts = [
            float(item['total'])
            for item in monthly_totals
        ]
     
    return render(request, 'expenses/dashboard.html', {
    'expenses': expenses,
    'total': total,
    'today_total': today_total,
    'monthly_total': monthly_total,
    'category_totals': category_totals,
    'category_labels': category_labels,
'category_amounts': category_amounts,
'monthly_labels': monthly_labels,
'monthly_amounts': monthly_amounts,
'monthly_budget': monthly_budget,
'remaining_budget': remaining_budget,
'budget_percentage': budget_percentage,
'budget': budget,
'budget_alert': budget_alert,
'budget_progress_color': budget_progress_color,
'budget_progress_width': budget_progress_width,
})

@login_required
def export_expenses(request):

    expenses = Expense.objects.filter(
        user=request.user
    ).values(
        'title',
        'amount',
        'category',
        'date',
        'description'
    )

    df = pd.DataFrame(list(expenses))

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )

    response['Content-Disposition'] = 'attachment; filename="My_Expenses.xlsx"'

    df.to_excel(response, index=False, sheet_name='Expenses')

    return response
@login_required
def add_expense(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)

        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()
            return redirect('dashboard')
    else:
        form = ExpenseForm()

    return render(request, 'expenses/add_expense.html', {
        'form': form
    })


@login_required
def edit_expense(request, id):
    expense = get_object_or_404(
        Expense, id=id, user=request.user
    )

    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense)

        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ExpenseForm(instance=expense)

    return render(request, 'expenses/edit_expense.html', {
        'form': form,
        'expense': expense
        
    })


@login_required
def delete_expense(request, id):
    expense = get_object_or_404(
        Expense, id=id, user=request.user
    )

    if request.method == 'POST':
        expense.delete()
        return redirect('dashboard')

    return render(request, 'expenses/delete_expense.html', {
        'expense': expense
    })
@login_required
def set_budget(request):

    today = timezone.localdate()

    budget = Budget.objects.filter(
        user=request.user,
        month=today.month,
        year=today.year
    ).first()

    if request.method == 'POST':
        form = BudgetForm(request.POST, instance=budget)

        if form.is_valid():
            budget_obj = form.save(commit=False)
            budget_obj.user = request.user
            budget_obj.month = today.month
            budget_obj.year = today.year
            budget_obj.save()

            return redirect('dashboard')

    else:
        form = BudgetForm(instance=budget)

    return render(request, 'expenses/set_budget.html', {
        'form': form
    })
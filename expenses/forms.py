
from django import forms
from .models import Expense, Budget


class ExpenseForm(forms.ModelForm):

    class Meta:
        model = Expense

        fields = [
            'title',
            'amount',
            'category',
            'date',
            'description',
        ]

        widgets = {
            'date': forms.DateInput(
                attrs={'type': 'date'}
            ),
            'description': forms.Textarea(
                attrs={'rows': 3}
            ),
        }

    def clean_title(self):
        title = self.cleaned_data.get('title')

        if not title or not title.strip():
            raise forms.ValidationError(
                "Expense title cannot be empty."
            )

        return title.strip()

    def clean_amount(self):
        amount = self.cleaned_data.get('amount')

        if amount is None or amount <= 0:
            raise forms.ValidationError(
                "Amount must be greater than zero."
            )

        return amount


class BudgetForm(forms.ModelForm):

    class Meta:
        model = Budget

        fields = ['monthly_limit']

        widgets = {
            'monthly_limit': forms.NumberInput(
                attrs={
                    'placeholder': 'Enter monthly budget',
                    'min': '0.01',
                    'step': '0.01'
                }
            ),
        }

    def clean_monthly_limit(self):
        limit = self.cleaned_data.get('monthly_limit')

        if limit is None or limit <= 0:
            raise forms.ValidationError(
                "Monthly budget must be greater than zero."
            )

        return limit

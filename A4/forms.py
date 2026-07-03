from django import forms

class FeedbackForm(forms.Form):
    Your_feedback = forms.CharField()
    First_Name =forms.CharField()
    Last_Name =forms.CharField()
    Email = forms.EmailField()
    Age = forms.CharField()
    How_satisfied_were_you_with_the_product_you_received = forms.CharField()
    Did_the_product_your_expectations = forms.CharField()
    How_likely_are_you_to_recommend_our_product_to_others = forms.CharField()

  



from django.shortcuts import render,redirect
from .forms import FeedbackForm

def feedback(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            print(data)
            return redirect('success')
    else:
        form = FeedbackForm()
        
    return render(request, 'A4/feedback.html', {'form':form})
    


def success(request):
    return render(request, 'A4/success.html')



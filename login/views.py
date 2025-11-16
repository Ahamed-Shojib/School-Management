from django.shortcuts import render
from .models import Login
from .froms import LoginForm
from django.contrib.auth import login,authenticate

# Create your views here.

def LoginPage(request):
    form = LoginForm()
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            # Process the form data (e.g., authenticate user)
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return render(request, 'login/success.html', {'user': user})
            return render(request, 'default/index.html', {'user': user})
        else:
            form = LoginForm()
    return render(request, 'login/login.html', context={'form': form})



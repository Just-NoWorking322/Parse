from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .forms import RegisterForm

def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            User.objects.create_user(
                username=form.cleaned_data["username"],
                password=form.cleaned_data["password"]
            )
            return redirect("/")
    else:
        form = RegisterForm()
    return render(
        request,
        "register.html",
        {"form": form}
    )

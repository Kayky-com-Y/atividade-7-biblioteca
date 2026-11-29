from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.contrib.auth.views import LoginView

from .forms import UserForm


class UserCreateView(CreateView):
    form_class = UserForm
    template_name = "users/cadastro.html"
    success_url = reverse_lazy("users:login")

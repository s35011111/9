from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponseRedirect

from django.views.generic import CreateView, TemplateView
from django.urls import reverse_lazy
from django.contrib.auth import login, logout
from .forms import CustomUserCreationForm
from .models import CustomUser


class RegisterView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'users/register.html'
    success_url = reverse_lazy('dashboard')

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response


class LogoutConfirmView(LoginRequiredMixin, TemplateView):
    template_name = 'users/logout_confirm.html'


def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return HttpResponseRedirect('/')
    else:
        return HttpResponseRedirect('/users/logout/confirm/')






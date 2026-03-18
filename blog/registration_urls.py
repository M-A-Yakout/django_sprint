from django.urls import path
from django.views.generic import CreateView
from django.urls import reverse_lazy
from .forms import UserRegistrationForm

urlpatterns = [
    path('', CreateView.as_view(
        template_name='registration/registration_form.html',
        form_class=UserRegistrationForm,
        success_url=reverse_lazy('blog:index'),
    ), name='registration'),
]

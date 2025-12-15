from django.utils import timezone
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
# Create your views here.
from django.views.generic import (
    TemplateView, ListView, CreateView,
    UpdateView, DeleteView, DetailView)
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse_lazy, reverse
from django.shortcuts import redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import Receiver, Message, MailingList, EmailLog
from .forms import ReceiverForm, MessageForm, MailingListForm
from django.shortcuts import get_object_or_404
from django.views import View


# ========
@method_decorator(cache_page(60*15), name='dispatch')
class StatisticsView(LoginRequiredMixin, TemplateView):
    template_name = 'mailing_list/statistics.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        context.update({
            'mail_lists_count':
                EmailLog.objects.filter(owner=user, status='sent').count(),
            'mail_lists_failure':
                EmailLog.objects.filter(owner=user, status='failure').count(),
            'messages_count':
                Message.objects.filter(owner=user).count(),
        })
        return context


# ========

@method_decorator(cache_page(60*15), name='dispatch')
class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'mailing_list/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        context.update({
            'mailing_sendings':
                MailingList.objects.filter(owner=user, status='sending').count(),
            'receivers_count':
                Receiver.objects.filter(owner=user).count(),
            'messages_count':
                Message.objects.filter(owner=user).count(),
            'mail_lists_count':
                MailingList.objects.filter(owner=user).count(),
            'recent_mail_list':
                MailingList.objects.filter(owner=user).order_by('-created_at')[:5],
        })
        return context


# ==========


@method_decorator(cache_page(60*15), name='dispatch')
class ReceiverListView(LoginRequiredMixin, ListView):
    model = Receiver
    template_name = 'mailing_list/receiver_list.html'
    context_object_name = 'receivers'
    paginate_by = 10

    def get_queryset(self):
        if self.request.user.role == 'manager':
            return Receiver.objects.all()
        return Receiver.objects.filter(owner=self.request.user).order_by('name')


class ReceiverCreateView(PermissionRequiredMixin, CreateView):
    model = Receiver
    form_class = ReceiverForm
    template_name = 'mailing_list/receiver_form.html'
    success_url = reverse_lazy('receiver_list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        messages.success(self.request, 'Receiver added successfully!')
        return super().form_valid(form)


class ReceiverUpdateView(PermissionRequiredMixin, UpdateView):
    model = Receiver
    form_class = ReceiverForm
    template_name = 'mailing_list/receiver_form.html'
    success_url = reverse_lazy('receiver_list')

    def get_queryset(self):
        return Receiver.objects.filter(owner=self.request.user)

    def form_valid(self, form):
        messages.success(self.request, 'Receiver updated successfully!')
        return super().form_valid(form)


class ReceiverDeleteView(PermissionRequiredMixin, DeleteView):
    model = Receiver
    template_name = 'mailing_list/receiver_confirm_delete.html'
    success_url = reverse_lazy('receiver_list')

    def get_queryset(self):
        return Receiver.objects.filter(owner=self.request.user)

    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Receiver deleted successfully!')
        return super().delete(request, *args, **kwargs)


# ==========
@method_decorator(cache_page(60*15), name='dispatch')
class MessageListView(LoginRequiredMixin, ListView):
    model = Message
    template_name = 'mailing_list/message_list.html'
    context_object_name = 'messages'
    paginate_by = 10

    def get_queryset(self):
        if self.request.user.role == 'manager':
            return Message.objects.all()
        return Message.objects.filter(owner=self.request.user).order_by('-created_at')


class MessageCreateView(PermissionRequiredMixin, CreateView):
    model = Message
    form_class = MessageForm
    template_name = 'mailing_list/message_form.html'
    success_url = reverse_lazy('message_list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        messages.success(self.request, 'Message created successfully!')
        return super().form_valid(form)


class MessageUpdateView(PermissionRequiredMixin, UpdateView):
    model = Message
    form_class = MessageForm
    template_name = 'mailing_list/message_form.html'
    success_url = reverse_lazy('message_list')

    def get_queryset(self):
        return Message.objects.filter(owner=self.request.user)

    def form_valid(self, form):
        messages.success(self.request, 'Message updated successfully!')
        return super().form_valid(form)


class MessageDeleteView(PermissionRequiredMixin, DeleteView):
    model = Message
    template_name = 'mailing_list/message_confirm_delete.html'
    success_url = reverse_lazy('message_list')

    def get_queryset(self):
        return Message.objects.filter(owner=self.request.user)

    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Message deleted successfully!')
        return super().delete(request, *args, **kwargs)


# ===========
@method_decorator(cache_page(60*15), name='dispatch')
class MailingListView(LoginRequiredMixin, ListView):
    model = MailingList
    template_name = 'mailing_list/mail_list.html'
    context_object_name = 'mail_list'
    paginate_by = 10

    def get_queryset(self):
        if self.request.user.role == 'manager':
            return MailingList.objects.all()
        return MailingList.objects.filter(owner=self.request.user).order_by('-created_at')


class MailingListCreateView(PermissionRequiredMixin, CreateView):
    model = MailingList
    form_class = MailingListForm
    template_name = 'mailing_list/mail_list_form.html'
    success_url = reverse_lazy('mail_list')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def form_valid(self, form):
        form.instance.owner = self.request.user
        response = super().form_valid(form)
        return response


class MailingListUpdateView(PermissionRequiredMixin, UpdateView):
    model = MailingList
    form_class = MailingListForm
    template_name = 'mailing_list/mail_list_form.html'

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def get_success_url(self):
        return reverse('mail_list_detail', kwargs={'pk': self.object.pk})


class MailingListDetailView(LoginRequiredMixin, DetailView):
    model = MailingList
    template_name = 'mailing_list/mail_list_detail.html'
    context_object_name = 'mail_list'

    def get_queryset(self):
        if self.request.user.role == 'manager':
            return MailingList.objects.all()
        return MailingList.objects.filter(owner=self.request.user)


class MailingListDeleteView(PermissionRequiredMixin, DeleteView):
    model = MailingList
    template_name = 'mailing_list/mail_list_confirm_delete.html'
    success_url = reverse_lazy('mail_list')

    def get_queryset(self):
        return MailingList.objects.filter(owner=self.request.user)

    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Mailing list deleted successfully!')
        return super().delete(request, *args, **kwargs)

# ===========


class SendMailingView(LoginRequiredMixin, View):
    def post(self, request, pk):
        mail_list = get_object_or_404(MailingList, pk=pk, owner=request.user)
        mail_list.status = 'запущена'
        mail_list.date_started = timezone.now()
        mail_list.save()
        log = EmailLog.objects.create(
            owner=request.user,
            mailing_list=mail_list,
        )

        receivers = mail_list.receivers.all()
        sent_count = 0
        log.status = 'успешно'

        for receiver in receivers:
            try:
                send_mail(
                    subject=mail_list.message.topic,
                    message=mail_list.message.content,
                    from_email=settings.EMAIL_HOST_USER,
                    recipient_list=[receiver.email],
                    fail_silently=False,)
                sent_count += 1

                log.server_response += 'OK '

            except Exception as e:
                log.status = 'не успешно'
                log.server_response += f"{str(e)} "

            log.save()

        mail_list.date_finished = timezone.now()
        mail_list.save()

        mail_list.status = 'завершена'
        mail_list.save()

        return redirect('mail_list_detail', pk=pk)

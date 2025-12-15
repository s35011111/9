from django.urls import path
from django.views.decorators.cache import cache_page

from . import views

urlpatterns = [
    path('', cache_page(60*15)(views.DashboardView.as_view()), name='dashboard'),

    path('receivers/', cache_page(60*15)(views.ReceiverListView.as_view()), name='receiver_list'),
    path('receivers/create/', views.ReceiverCreateView.as_view(), name='receiver_create'),
    path('receivers/<int:pk>/edit/', views.ReceiverUpdateView.as_view(), name='receiver_update'),
    path('receivers/<int:pk>/delete/', views.ReceiverDeleteView.as_view(), name='receiver_delete'),

    path('messages/', cache_page(60*15)(views.MessageListView.as_view()), name='message_list'),
    path('messages/create/', views.MessageCreateView.as_view(), name='message_create'),
    path('messages/<int:pk>/edit/', views.MessageUpdateView.as_view(), name='message_update'),
    path('messages/<int:pk>/delete/', views.MessageDeleteView.as_view(), name='message_delete'),

    path('mail_list/', cache_page(60*15)(views.MailingListView.as_view()), name='mail_list'),
    path('mail_list/create/', views.MailingListCreateView.as_view(), name='mail_list_create'),
    path('mail_list/<int:pk>/', views.MailingListDetailView.as_view(), name='mail_list_detail'),
    path('mail_list/<int:pk>/edit/', views.MailingListUpdateView.as_view(), name='mail_list_update'),
    path('mail_list/<int:pk>/delete/', views.MailingListDeleteView.as_view(), name='mail_list_delete'),
    path('mail-list/<int:pk>/send/',  views.SendMailingView.as_view(), name='send_mail'),

    path('statistics/', cache_page(60*15)(views.StatisticsView.as_view()), name='statistics'),
]

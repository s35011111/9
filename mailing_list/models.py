from django.db import models

# Create your models here.

from django.conf import settings


class Receiver(models.Model):
    email = models.EmailField()
    name = models.CharField(max_length=100)
    information = models.TextField(blank=True, null=True)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL,
                              on_delete=models.CASCADE,
                              related_name='receivers')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['email', 'owner']

    def __str__(self):
        return f"{self.name}: {self.email}"


class Message(models.Model):
    topic = models.CharField(max_length=200)
    content = models.TextField()
    owner = models.ForeignKey(settings.AUTH_USER_MODEL,
                              on_delete=models.CASCADE, related_name='messages')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.topic


class MailingList(models.Model):
    STATUS_CHOICES = [
        ('создана', 'Создана'),
        ('запущена', 'Запущена'),
        ('завершена', 'Завершена'),

    ]
    name = models.CharField(max_length=200)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL,
                              on_delete=models.CASCADE,
                              related_name='mailing_lists')
    receivers = models.ManyToManyField(Receiver, related_name='mailing_lists')
    message = models.ForeignKey(Message, on_delete=models.CASCADE, related_name='mailing_lists')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES,
                              default='создана')
    date_started = models.DateTimeField(blank=True, null=True)
    date_finished = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class EmailLog(models.Model):
    STATUS_CHOICES = [
        ('успешно', 'Успешно'),
        ('не успешно', 'Не успешно'),
    ]

    mailing_list = models.ForeignKey('MailingList', on_delete=models.CASCADE)
    sent_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)
    server_response = models.TextField(blank=True)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL,
                              on_delete=models.CASCADE, related_name='sent_emails')

    def __str__(self):
        return f"{self.owner.email} - {self.status}"

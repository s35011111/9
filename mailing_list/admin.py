from django.contrib import admin

# Register your models here.
from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Receiver, Message, MailingList

@admin.register(Receiver)
class ReceiverAdmin(admin.ModelAdmin):
    list_display = ['email','name','information','owner','created_at']
    search_fields = ['email','name','information','owner','created_at']

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ['topic', 'content', 'owner', 'created_at']
    list_filter = ['owner']
    search_fields = ['topic', 'content', 'owner', 'created_at']
    list_editable = [ 'content']

@admin.register(MailingList)
class MailingListAdmin(admin.ModelAdmin):
    list_display = ['name', 'owner', 'message','status','date_started','date_finished','created_at']
    list_filter = ['owner', 'status','date_started','date_finished','created_at']
    search_fields = ['name', 'owner', 'receivers','message','date_started','date_finished','created_at']


from django.contrib import admin
from .models import EmailLog


@admin.register(EmailLog)
class EmailLogAdmin(admin.ModelAdmin):
    list_display = ['owner', 'mailing_list', 'status', 'sent_at','server_response']
    list_filter = ['status', 'sent_at', 'mailing_list']
    search_fields = ['receiver__email', 'receiver__name', 'server_response']

    fieldsets = (
        ('Relationships', {
            'fields': ('mailing_list', 'owner')
        }),
    )



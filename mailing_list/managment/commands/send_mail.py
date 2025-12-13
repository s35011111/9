from django.core.management.base import BaseCommand, CommandError
from django.utils import timezone
from django.core.mail import send_mail
from django.conf import settings
from mailing_list.models import MailingList


class Command(BaseCommand):

    def add_arguments(self, parser):
        parser.add_argument(
            '--list-id',
            type=int,
            help='ID of mailing list to send',
        )

        parser.add_argument(
            '--all',
            action='store_true',
            help='Send ALL draft mailing lists',
        )



    def handle(self, *args, **options):

        if options['list_id']:
            mailing = MailingList.objects.get(id=options['list_id'])
            self.send_mailing_list(mailing, options['dry_run'])
            return

        if options['all']:
            draft_lists = MailingList.objects.filter(status='draft')
            for mailing in draft_lists:
                self.send_mailing_list(mailing, options['dry_run'])
            return


    def send_mailing_list(self, mailing, dry_run=False):
        self.stdout.write(f'\n Mailing List: {mailing.name} (ID: {mailing.id})')
        self.stdout.write(f' Message: {mailing.message.topic}')
        self.stdout.write(f' Receivers: {mailing.receivers.count()}')


        mailing.date_started = timezone.now()
        mailing.status = 'sending'
        mailing.save()

        sent_count = 0
        for receiver in mailing.receivers.all():
            try:
                send_mail(
                    subject=mailing.message.topic,
                    message=mailing.message.content,
                    from_email=settings.EMAIL_HOST_USER,
                    recipient_list=[receiver.email],
                    fail_silently=False,
                )
                sent_count += 1
                self.stdout.write(f'Sent to: {receiver.email}')
            except Exception as e:
                self.stdout.write(f' Failed {receiver.email}: {e}')

        mailing.date_finished = timezone.now()
        mailing.status = 'sent'
        mailing.save()

        self.stdout.write(self.style.SUCCESS(f'Sent {sent_count}/{mailing.receivers.count()} emails'))

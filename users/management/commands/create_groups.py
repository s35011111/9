
from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission


class Command(BaseCommand):
    def handle(self, *args, **options):
        groups = {
            'Users': ['add_mailing_lists', 'change_mailing_lists',
                      'delete_mailing_lists', 'view_mailing_lists',
                      'add_messages', 'change_messages', 'delete_messages',
                      'view_messages',
                      'add_receivers', 'change_receivers', 'delete_receivers',
                      'view_receivers',
                      'view_sent_emails'],

            'Managers': ['view_user', 'change_user',
                         'view_mailing_lists', 'view_messages',
                         'view_receivers', 'change_blogentry',
                         'view_sent_emails'],
        }
        for group_name, perm_codenames in groups.items():
            group, created = Group.objects.get_or_create(name=group_name)
            permissions = []
            for codename in perm_codenames:
                try:
                    perm = Permission.objects.get(codename=codename)
                    permissions.append(perm)
                except Permission.DoesNotExist:
                    print(f"Permission {codename} not found")
            group.permissions.set(permissions)
            print(f"Created {group_name} with {len(permissions)} permissions")
        admin_group, created = Group.objects.get_or_create(name='Admins')
        all_perms = Permission.objects.all()
        admin_group.permissions.set(all_perms)

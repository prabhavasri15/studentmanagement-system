from django.db import migrations


def seed_departments(apps, schema_editor):
    Department = apps.get_model('core', 'Department')
    for name in [
        'Computer Science',
        'Mathematics',
        'Physics',
    ]:
        Department.objects.get_or_create(name=name)


def unseed_departments(apps, schema_editor):
    Department = apps.get_model('core', 'Department')
    Department.objects.filter(name__in=['Computer Science','Mathematics','Physics']).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_departments, unseed_departments),
    ]

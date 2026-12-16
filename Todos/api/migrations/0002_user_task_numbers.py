from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


def populate_numbers(apps, schema_editor):
    Todo = apps.get_model('api', 'todo')
    Counter = apps.get_model('api', 'TaskCounter')
    db = schema_editor.connection.alias
    counts = {}
    for task in Todo.objects.using(db).order_by('pk').iterator():
        counts[task.User_id] = counts.get(task.User_id, 0) + 1
        Todo.objects.using(db).filter(pk=task.pk).update(task_number=counts[task.User_id])
    Counter.objects.using(db).bulk_create([
        Counter(user_id=user_id, last_number=number)
        for user_id, number in counts.items()
    ])


class Migration(migrations.Migration):
    dependencies = [('api', '0001_initial')]

    operations = [
        migrations.AddField(
            model_name='todo', name='task_number',
            field=models.PositiveIntegerField(null=True),
        ),
        migrations.CreateModel(
            name='TaskCounter',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('last_number', models.PositiveIntegerField(default=0)),
                ('user', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
            ],
        ),
        migrations.RunPython(populate_numbers, migrations.RunPython.noop),
        migrations.AlterField(
            model_name='todo', name='task_number',
            field=models.PositiveIntegerField(),
        ),
        migrations.AddConstraint(
            model_name='todo',
            constraint=models.UniqueConstraint(fields=['User', 'task_number'], name='unique_user_task_number'),
        ),
    ]

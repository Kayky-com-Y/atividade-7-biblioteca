from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('biblioteca', '0006_alter_author_id_alter_category_id_alter_livro_id'),
    ]

    operations = [
        migrations.AddField(
            model_name='livro',
            name='registered_by',
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name='livros_cadastrados',
                to=settings.AUTH_USER_MODEL,
                verbose_name='Cadastrado por',
            ),
        ),
    ]

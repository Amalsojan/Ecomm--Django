from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('orders', '0002_rename_owner_fields'),
    ]

    operations = [
        migrations.RenameField(
            model_name='order',
            old_name='customer',
            new_name='owner',
        ),
        migrations.RenameField(
            model_name='ordereditem',
            old_name='order',
            new_name='owner',
        ),
        migrations.AlterField(
            model_name='ordereditem',
            name='product',
            field=models.ForeignKey(
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name='added_carts',
                to='products.product',
            ),
        ),
        migrations.AlterField(
            model_name='ordereditem',
            name='owner',
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                related_name='added_items',
                to='orders.order',
            ),
        ),
    ]

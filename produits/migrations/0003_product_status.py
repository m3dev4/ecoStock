# Generated manually — restore status field removed in 0002

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('produits', '0002_remove_product_status'),
    ]

    operations = [
        migrations.AddField(
            model_name='product',
            name='status',
            field=models.CharField(
                choices=[
                    ('AVAILABLE', 'Disponible'),
                    ('RESERVED', 'Réservé'),
                    ('EXPIRED', 'Périmé'),
                ],
                default='AVAILABLE',
                max_length=20,
                verbose_name='État du produit',
            ),
        ),
    ]

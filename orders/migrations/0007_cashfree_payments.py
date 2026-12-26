from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('orders', '0006_email_otp'),
    ]

    operations = [
        migrations.AddField(
            model_name='order',
            name='payment_gateway',
            field=models.CharField(blank=True, default='', max_length=24),
        ),
        migrations.AddField(
            model_name='order',
            name='cashfree_order_id',
            field=models.CharField(blank=True, db_index=True, default='', max_length=64),
        ),
        migrations.AddField(
            model_name='order',
            name='cashfree_payment_id',
            field=models.CharField(blank=True, default='', max_length=80),
        ),
    ]

import datetime

from django.db import migrations, models
import django.db.models.deletion

# Вымышленные адреса пунктов выдачи: (адрес, открытие, закрытие).
POINTS = [
    ('ул. Ясеневая, 14', (9, 0), (21, 0)),
    ('пр. Студенческий, 45', (8, 0), (22, 0)),
    ('ул. Звёздная, 7', (10, 0), (20, 0)),
    ('мкр. Солнечный Берег, 21', (9, 0), (21, 0)),
    ('ул. Кленовая аллея, 3', (8, 0), (20, 0)),
    ('ул. Тихая, 58', (10, 0), (22, 0)),
    ('пр. Северного Сияния, 102', (9, 0), (23, 0)),
    ('ул. Яблоневая, 19', (9, 0), (20, 0)),
    ('ул. Лазурная, 11', (8, 30), (21, 30)),
    ('бул. Университетский, 6', (9, 0), (21, 0)),
]


def create_points(apps, schema_editor):
    PickupPoint = apps.get_model('marketplace', 'PickupPoint')
    for address, (oh, om), (ch, cm) in POINTS:
        PickupPoint.objects.get_or_create(
            address=address,
            defaults={'opens': datetime.time(oh, om), 'closes': datetime.time(ch, cm)})


def delete_points(apps, schema_editor):
    apps.get_model('marketplace', 'PickupPoint').objects.filter(
        address__in=[p[0] for p in POINTS]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('marketplace', '0005_phone_item_details_wallet'),
    ]

    operations = [
        migrations.CreateModel(
            name='PickupPoint',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('address', models.CharField(max_length=120, unique=True)),
                ('opens', models.TimeField()),
                ('closes', models.TimeField()),
            ],
            options={'ordering': ['id']},
        ),
        migrations.AddField(
            model_name='user',
            name='pickup_point',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL,
                                    related_name='users', to='marketplace.pickuppoint'),
        ),
        migrations.RunPython(create_points, delete_points),
    ]

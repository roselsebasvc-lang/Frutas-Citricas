from django.db import migrations, models


def add_citrus_and_photos(apps, schema_editor):
    Product = apps.get_model("catalog", "Product")
    photo_by_name = {
        "Bergamota": "images/tangerina.webp",
        "Grapefruit": "images/grapefruit.webp",
        "Laranja bahia": "images/laranja.webp",
        "Laranja pera": "images/laranja.webp",
        "Lima da pérsia": "images/lima.webp",
        "Limão siciliano": "images/limao.webp",
        "Limão tahiti": "images/lima.webp",
        "Tangerina ponkan": "images/tangerina.webp",
    }
    for name, image in photo_by_name.items():
        Product.objects.filter(name=name).update(image=image)

    new_products = [
        {
            "name": "Cidra",
            "variety": "Casca perfumada e sabor delicado",
            "price": "14.90",
            "category": "Outros cítricos",
            "image": "images/limao.webp",
            "emoji": "🍋",
        },
        {
            "name": "Clementina",
            "variety": "Doce, pequena e fácil de descascar",
            "price": "8.90",
            "category": "Tangerinas",
            "image": "images/tangerina.webp",
            "emoji": "🍊",
        },
        {
            "name": "Kumquat (kinkan)",
            "variety": "Casca doce e polpa cítrica",
            "price": "24.90",
            "category": "Outros cítricos",
            "image": "images/tangerina.webp",
            "emoji": "🍊",
        },
        {
            "name": "Laranja sanguínea",
            "variety": "Polpa colorida e sabor marcante",
            "price": "12.50",
            "category": "Laranjas",
            "image": "images/laranja.webp",
            "emoji": "🍊",
        },
        {
            "name": "Limão cravo",
            "variety": "Aroma intenso e casca fina",
            "price": "6.50",
            "category": "Limões",
            "image": "images/limao.webp",
            "emoji": "🍋",
        },
        {
            "name": "Limão galego",
            "variety": "Pequeno, ácido e aromático",
            "price": "7.50",
            "category": "Limões",
            "image": "images/lima.webp",
            "emoji": "🍋",
        },
        {
            "name": "Pomelo",
            "variety": "Grande, suculento e suave",
            "price": "15.90",
            "category": "Outros cítricos",
            "image": "images/pomelo.webp",
            "emoji": "🍈",
        },
        {
            "name": "Tangerina murcott",
            "variety": "Doce, aromática e suculenta",
            "price": "9.90",
            "category": "Tangerinas",
            "image": "images/tangerina.webp",
            "emoji": "🍊",
        },
    ]
    for product in new_products:
        Product.objects.get_or_create(name=product["name"], defaults=product)


def remove_added_citrus(apps, schema_editor):
    Product = apps.get_model("catalog", "Product")
    Product.objects.filter(
        name__in=[
            "Cidra",
            "Clementina",
            "Kumquat (kinkan)",
            "Laranja sanguínea",
            "Limão cravo",
            "Limão galego",
            "Pomelo",
            "Tangerina murcott",
        ]
    ).delete()


class Migration(migrations.Migration):
    dependencies = [("catalog", "0001_initial")]

    operations = [
        migrations.AddField(
            model_name="product",
            name="image",
            field=models.CharField(blank=True, default="", max_length=160, verbose_name="foto"),
            preserve_default=False,
        ),
        migrations.RunPython(add_citrus_and_photos, remove_added_citrus),
    ]

from django.db import migrations, models


def add_demo_products(apps, schema_editor):
    Product = apps.get_model("catalog", "Product")
    Product.objects.bulk_create([
        Product(name="Laranja pera", variety="Doce e suculenta", price="6.90", category="Laranjas", emoji="🍊", is_featured=True),
        Product(name="Tangerina ponkan", variety="Fácil de descascar", price="8.50", category="Tangerinas", emoji="🍊", is_featured=True),
        Product(name="Limão tahiti", variety="Fresco e aromático", price="5.90", category="Limões", emoji="🍋"),
        Product(name="Limão siciliano", variety="Perfume da estação", price="12.90", category="Limões", emoji="🍋", is_featured=True),
        Product(name="Laranja bahia", variety="Sem sementes", price="9.90", category="Laranjas", emoji="🍊"),
        Product(name="Lima da pérsia", variety="Leve e delicada", price="10.50", category="Outros cítricos", emoji="🍈"),
        Product(name="Grapefruit", variety="Agridoce e vibrante", price="14.90", category="Outros cítricos", emoji="🍊"),
        Product(name="Bergamota", variety="Colhida no ponto", price="7.90", category="Tangerinas", emoji="🍊"),
    ])


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Product",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120, verbose_name="nome")),
                ("variety", models.CharField(blank=True, max_length=120, verbose_name="variedade")),
                ("description", models.TextField(blank=True, verbose_name="descrição")),
                ("price", models.DecimalField(decimal_places=2, max_digits=7, verbose_name="preço por kg")),
                ("category", models.CharField(default="Frutas", max_length=40, verbose_name="categoria")),
                ("emoji", models.CharField(default="🍊", max_length=8, verbose_name="ícone")),
                ("is_featured", models.BooleanField(default=False, verbose_name="destaque")),
                ("is_available", models.BooleanField(default=True, verbose_name="disponível")),
            ],
            options={"verbose_name": "produto", "verbose_name_plural": "produtos", "ordering": ["name"]},
        ),
        migrations.RunPython(add_demo_products, migrations.RunPython.noop),
    ]

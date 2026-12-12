from django.db import migrations


def replace_catalog(apps, schema_editor):
    Product = apps.get_model("catalog", "Product")
    products = [
        ("Laranja", "Doce e suculenta", "Laranjas", "laranja", "🍊", "6.90"),
        ("Limão siciliano", "Aromático, com casca perfumada", "Limões", "limao-siciliano", "🍋", "12.90"),
        ("Limão Tahiti", "Suculento e versátil", "Limões", "limao-tahiti", "🍋", "5.90"),
        ("Limão galego", "Pequeno, ácido e muito aromático", "Limões", "limao-galego", "🍋", "7.50"),
        ("Lima da Pérsia", "Suave, delicada e pouco ácida", "Limões", "lima-persia", "🍈", "10.50"),
        ("Tangerina mexerica", "Fácil de descascar e bem perfumada", "Tangerinas", "tangerina-mexerica", "🍊", "8.50"),
        ("Bergamota", "Doce e colhida no ponto", "Tangerinas", "bergamota", "🍊", "7.90"),
        ("Poncã", "Polpa macia e sabor marcante", "Tangerinas", "ponca", "🍊", "8.90"),
        ("Toranja (grapefruit)", "Agridoce e refrescante", "Outros cítricos", "toranja", "🍊", "14.90"),
        ("Pomelo", "Grande, suculento e suave", "Outros cítricos", "pomelo", "🍈", "15.90"),
        ("Cidra", "Casca espessa e aroma cítrico intenso", "Outros cítricos", "cidra", "🍋", "14.90"),
        ("Acerola", "Pequena, fresca e levemente ácida", "Outras frutas", "acerola", "🍒", "9.90"),
        ("Abacaxi", "Doce, tropical e muito suculento", "Outras frutas", "abacaxi", "🍍", "8.90"),
        ("Maracujá", "Aromático, intenso e refrescante", "Outras frutas", "maracuja", "🟡", "12.90"),
        ("Ameixa", "Polpa macia e casca aveludada", "Outras frutas", "ameixa", "🟣", "13.90"),
        ("Amora", "Doce e delicada, colhida madura", "Outras frutas", "amora", "🫐", "18.90"),
        ("Caju", "Fruta tropical de polpa suculenta", "Outras frutas", "caju", "🍎", "11.90"),
        ("Kiwi", "Polpa verde, fresca e equilibrada", "Outras frutas", "kiwi", "🥝", "17.90"),
    ]
    Product.objects.all().delete()
    Product.objects.bulk_create([
        Product(name=name, variety=variety, price=price, category=category,
                image=f"images/{image}.webp", emoji=emoji,
                is_featured=index < 4, is_available=True)
        for index, (name, variety, category, image, emoji, price) in enumerate(products)
    ])


class Migration(migrations.Migration):
    dependencies = [("catalog", "0002_more_citrus_and_product_images")]
    operations = [migrations.RunPython(replace_catalog, migrations.RunPython.noop)]

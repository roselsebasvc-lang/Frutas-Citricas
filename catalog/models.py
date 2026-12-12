from django.db import models


class Product(models.Model):
    name = models.CharField("nome", max_length=120)
    variety = models.CharField("variedade", max_length=120, blank=True)
    description = models.TextField("descrição", blank=True)
    price = models.DecimalField("preço por kg", max_digits=7, decimal_places=2)
    category = models.CharField("categoria", max_length=40, default="Frutas")
    image = models.CharField("foto", max_length=160, blank=True)
    emoji = models.CharField("ícone", max_length=8, default="🍊")
    is_featured = models.BooleanField("destaque", default=False)
    is_available = models.BooleanField("disponível", default=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "produto"
        verbose_name_plural = "produtos"

    def __str__(self):
        return self.name

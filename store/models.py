from django.db import models
from django.utils.text import slugify

class Category(models.Model):
    name = models.CharField("Nomi", max_length=100, unique=True)
    slug = models.SlugField(unique=True, blank=True)

    class Meta:
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"
        ordering = ["name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Book(models.Model):
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True,
                                 related_name="books", verbose_name="Kategoriya")
    title = models.CharField("Kitob nomi", max_length=200)
    author = models.CharField("Muallif", max_length=150)
    description = models.TextField("Tavsif", blank=True)
    price = models.DecimalField("Narxi (so'm)", max_digits=12, decimal_places=0)
    cover = models.ImageField("Muqova rasmi", upload_to="books/", blank=True, null=True)
    stock = models.PositiveIntegerField("Ombordagi soni", default=10)
    featured = models.BooleanField("Tavsiya etilgan", default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Kitob"
        verbose_name_plural = "Kitoblar"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class Order(models.Model):
    STATUS_CHOICES = [
        ("new", "Yangi"),
        ("processing", "Jarayonda"),
        ("sent", "Yuborildi"),
        ("done", "Yakunlandi"),
    ]
    customer_name = models.CharField("Mijoz ismi", max_length=150)
    phone = models.CharField("Telefon", max_length=30)
    address = models.TextField("Manzil")
    note = models.TextField("Izoh", blank=True)
    total = models.DecimalField("Jami", max_digits=12, decimal_places=0)
    status = models.CharField("Holati", max_length=20, choices=STATUS_CHOICES, default="new")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Buyurtma"
        verbose_name_plural = "Buyurtmalar"
        ordering = ["-created_at"]

    def __str__(self):
        return f"Buyurtma #{self.pk} — {self.customer_name}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    book = models.ForeignKey(Book, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField("Soni")
    price = models.DecimalField("Buyurtma paytidagi narx", max_digits=12, decimal_places=0)

    def __str__(self):
        return f"{self.book.title} x {self.quantity}"

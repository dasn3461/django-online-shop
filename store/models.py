from django.db import models
from category.models import Category
from django.urls import reverse
from accounts.models import Account
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db.models import Avg, Count


# Variation Category Choices
variation_category_choice = (
    ('color', 'Color'),
    ('size', 'Size'),
    ('storage', 'Storage'),
)


# Product Model
class Product(models.Model):

    product_name = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(max_length=200, unique=True)
    description = models.TextField(max_length=500, blank=True)
    price = models.IntegerField()
    images = models.ImageField(upload_to='photos/products')
    stock = models.IntegerField()
    is_available = models.BooleanField(default=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    available_variations = models.ManyToManyField(
        'VariationOption',
        blank=True
    )

    created_date = models.DateTimeField(auto_now_add=True)
    modified_date = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.product_name

    def get_url(self):
        return reverse('product_detail', args=[self.category.slug, self.slug])

    def averageReview(self):
        reviews = ReviewRating.objects.filter(
            product=self,
            status=True
        ).aggregate(average=Avg('rating'))

        avg = 0

        if reviews['average'] is not None:
            avg = float(reviews['average'])

        return avg

    def countReview(self):
        reviews = ReviewRating.objects.filter(
            product=self,
            status=True
        ).aggregate(count=Count('id'))

        count = 0

        if reviews['count'] is not None:
            count = int(reviews['count'])

        return count


# Variation Manager
class VariationManager(models.Manager):

    def colors(self):
        return self.filter(
            variation_category='color',
            is_active=True
        )

    def sizes(self):
        return self.filter(
            variation_category='size',
            is_active=True
        )

    def storages(self):
        return self.filter(
            variation_category='storage',
            is_active=True
        )


# Variation Model
class Variation(models.Model):

    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    variation_category = models.CharField(
        max_length=100,
        choices=variation_category_choice
    )
    variation_value = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    created_date = models.DateTimeField(auto_now=True)

    objects = VariationManager()

    def __str__(self):
        return self.variation_value


# Review Rating Model
class ReviewRating(models.Model):

    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    user = models.ForeignKey(Account, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100, blank=True)
    review = models.TextField(max_length=500, blank=True)

    rating = models.FloatField(
        validators=[
            MinValueValidator(0.5),
            MaxValueValidator(5)
        ]
    )

    ip = models.CharField(max_length=45, blank=True)
    status = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.subject


# Product Gallery Model
class ProductGallery(models.Model):

    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='store/products', max_length=255)

    def __str__(self):
        return self.product.product_name


# Variation Option Manager
class VariationOptionManager(models.Manager):

    def colors(self):
        return self.filter(
            variation_category='color',
            is_active=True
        )

    def sizes(self):
        return self.filter(
            variation_category='size',
            is_active=True
        )

    def storages(self):
        return self.filter(
            variation_category='storage',
            is_active=True
        )


# Default Variation Options
class VariationOption(models.Model):

    variation_category = models.CharField(
        max_length=100,
        choices=variation_category_choice
    )

    variation_value = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)

    objects = VariationOptionManager()

    def __str__(self):
        return f'{self.variation_category}: {self.variation_value}'

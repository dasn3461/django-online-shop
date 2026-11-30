from django.contrib import admin
from .models import Product, Variation, ReviewRating, ProductGallery, VariationOption
import admin_thumbnails


# Product Gallery Admin
@admin_thumbnails.thumbnail('image')
class ProductGalleryAdmin(admin.TabularInline):
    model = ProductGallery
    extra = 1


# Product Admin
class ProductAdmin(admin.ModelAdmin):
    list_display = ('product_name', 'price', 'stock', 'category', 'is_available', 'modified_date')
    prepopulated_fields = {'slug': ('product_name',)}
    search_fields = ('product_name',)
    filter_horizontal = ('available_variations',)
    inlines = [ProductGalleryAdmin]


# Variation Admin
class VariationAdmin(admin.ModelAdmin):
    list_display = ('product', 'variation_category', 'variation_value', 'is_active')
    list_editable = ('is_active',)
    list_filter = ('product', 'variation_category', 'variation_value')


# Review Rating Admin
class ReviewRatingAdmin(admin.ModelAdmin):
    list_display = ('subject', 'product', 'user', 'rating', 'status', 'created_at', 'updated_at')
    list_editable = ('status',)
    list_filter = ('status', 'rating', 'created_at')
    search_fields = ('subject', 'review', 'user__email', 'product__product_name')


# Default Variation Option Admin
class VariationOptionAdmin(admin.ModelAdmin):
    list_display = ('variation_category', 'variation_value', 'is_active')
    list_editable = ('is_active',)
    list_filter = ('variation_category', 'is_active')
    search_fields = ('variation_value',)


# Register Models
admin.site.register(Product, ProductAdmin)
admin.site.register(Variation, VariationAdmin)
admin.site.register(ReviewRating, ReviewRatingAdmin)
admin.site.register(VariationOption, VariationOptionAdmin)
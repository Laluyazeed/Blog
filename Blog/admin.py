from django.contrib import admin

from .models import Post, Author, Tag, Review, Products, Cart, Profile, Todo

# Register your models here


class PostAdmin(admin.ModelAdmin):
    list_filter = ("author", "tags", "date",)
    list_display = ("title", "date", "author",)
    prepopulated_fields = {"slug": ("title",)}

class ProductsAdmin(admin.ModelAdmin):
    list_filter = ("Product_Name", "Product_Price")
    list_display = ("Product_Name", "Product_Price")


admin.site.register(Post, PostAdmin)
admin.site.register(Author)
admin.site.register(Tag)
admin.site.register(Review)
admin.site.register(Cart)
admin.site.register(Profile)
admin.site.register(Todo)
admin.site.register(Products, ProductsAdmin)
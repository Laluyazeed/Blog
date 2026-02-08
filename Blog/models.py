from django.db import models
from django.core.validators import MinLengthValidator

# Create your models here.


class Tag(models.Model):
    caption = models.CharField(max_length=20)

    def __str__(self):
      return self.caption


class Author(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email_address = models.EmailField()

    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def __str__(self):
        return self.full_name()


class Post(models.Model):
    title = models.CharField(max_length=150)
    excerpt = models.CharField(max_length=200)
    image = models.ImageField(upload_to='Images')
    date = models.DateField(auto_now=True)
    slug = models.SlugField(unique=True, db_index=True)
    content = models.TextField(validators=[MinLengthValidator(10)])
    author = models.ForeignKey(
        Author, on_delete=models.SET_NULL, null=True, related_name="posts")
    tags = models.ManyToManyField(Tag)

class Review(models.Model):
  user_name = models.CharField(max_length=100)
  email_address = models.EmailField()
  review_text = models.TextField()

class Products(models.Model):
    Product_Image = models.ImageField(upload_to='Images')
    Product_Name = models.CharField(max_length=50)
    Product_Price = models.IntegerField()
    Product_Description = models.TextField()
    Product_Seller_Details = models.TextField()
    Product_Cart_Status = models.BooleanField(default='False')
    def __str__(self):
        return self.Product_Name

from django.contrib.auth.models import User

class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    Cart_Image = models.ImageField(upload_to='Images')
    Cart_Name = models.CharField(max_length=50)
    Cart_Price = models.IntegerField()
    Cart_Status = models.BooleanField(default='False')
    Cart_id = models.CharField(max_length=50)
    Cart_qty = models.IntegerField(default=1)
    # class Meta:
    #     unique_together = ["Cart_Name", "Cart_Price"]
    def __str__(self):
        return self.Cart_Name    
    @property
    def get_total(self):
        total = self.Cart_qty * self.Cart_Price
        return total
    

    

class Profile(models.Model):
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    bio = models.CharField(max_length=100)

class Todo(models.Model):
    task = models.CharField(max_length=200)
  
    def __str__(self):
        return f"{self.task}"
    
  
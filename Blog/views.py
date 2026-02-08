from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout
from . models import Review, Post, Products, Cart, Profile, Todo
from django.urls import reverse
from django.views.decorators.csrf import csrf_exempt
from . forms import CustomUserCreationForm
from django.shortcuts import get_object_or_404
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from django.http import HttpResponseRedirect, HttpResponse
from .forms import ReviewForm, PostForm, ProductForm
from django.contrib.auth.decorators import login_required 
# Create your views here.

def home(request):
    return render(request, 'base.html')


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('starting-page')  
    else:
        form = AuthenticationForm()
    return render(request, 'blog/Login and Register/login.html', {'form': form})
def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Log the user in immediately after registration
            login(request, user)
            return redirect('login')  
    else:
        form = CustomUserCreationForm()
    return render(request, 'blog/Login and Register/register.html', {'form': form}) 



def logincart(request,id):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            product = Products.objects.get(id=id)
            return render(request, "blog/product.html",{
        'product': product
    })
    else:
        form = AuthenticationForm()
    return render(request, 'blog/Login and Register/login.html', {'form': form})



def adminlogincart(request,id):
    if request.method == 'POST':
        name = request.POST.get('uname')
        password = request.POST.get('pass')

        user = authenticate(request, username=name, password=password)
        if user is not None:
            login(request, user)
            return render(request,'product.html',{
                'id':id
            })
        else:
            return HttpResponse('Error, user does not exist')


    return render(request, 'blog/admin/adminlogincart.html', {})


# Create your views here.
def deletepost(request,id):
    d=Post.objects.get(id=id)
    d.delete()
    return redirect('editpost')

def deleteproduct(request,id):
    d=Products.objects.get(id=id)
    d.delete()
    return redirect('editproduct')

def starting_page(request):
    latest_posts = Post.objects.all().order_by("-date")[:3]
    return render(request, "blog/index.html", {
      "posts": latest_posts
    })


def posts(request):
    all_posts = Post.objects.all().order_by("-date")
    return render(request, "blog/all-posts.html", {
      "all_posts": all_posts
    })


def post_detail(request, slug):
    identified_post = get_object_or_404(Post, slug=slug)
    return render(request, "blog/post-detail.html", {
      "post": identified_post,
      "post_tags": identified_post.tags.all()
    })




def contact(request):
    if request.method == 'POST':
        form = ReviewForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('thank-you')

    else:
        form = ReviewForm()

    return render(request, "blog/contact.html", {
        "form": form
    })


def thank_you(request):
    return render(request, "blog/thank_you.html")

def products(request):
    product = Products.objects.all()
    return render(request, "blog/products.html",{
        'product': product
    })

def product(request,id):
    product = Products.objects.get(id=id)    
    return render(request, "blog/product.html",{
        'product': product,
    })

def logoutuser(request):
    logout(request)
    return redirect('starting-page')

def adminpage(request):
    form = Post.objects.all()
    return render(request, "blog/admin/adminpage.html",{
        'form': form
    })

def editpost(request):
    form = Post.objects.all()
    return render(request, "blog/admin/editpost.html",{
        'form': form
    })

def editproduct(request):
    form = Products.objects.all()
    return render(request, "blog/admin/editproduct.html",{
        'form': form
    })

def message(request):
    form = Review.objects.all()
    return render(request, "blog/admin/message.html",{
        'form': form
    })

def adminpage(request):
    return render(request, "blog/admin/adminpage.html")

def updatepost(request,id):
    myobj = Post.objects.get(id=id)
    form = PostForm(instance=myobj)
    if request.method == 'POST':  
        form = PostForm(request.POST, request.FILES, instance=myobj)     
        if form.is_valid():
            form.save()
            return redirect('editpost')
    return render(request, 'blog/admin/updatepost.html', {
        'form': form
    })

def updateproduct(request,id):
    myobj = Products.objects.get(id=id)
    form = ProductForm(instance=myobj)
    if request.method == 'POST':  
        form = ProductForm(request.POST, request.FILES, instance=myobj)     
        if form.is_valid():
            form.save()
            return redirect('editproduct')
    return render(request, 'blog/admin/updateproduct.html', {
        'form': form
    })



def addpost(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('editpost') 
    else:
        form = PostForm()
    return render(request, 'blog/admin/addpost.html', {
        'form': form
    })

def addproduct(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('editproduct') 
    else:
        form = ProductForm()
    return render(request, 'blog/admin/addproduct.html', {
        'form': form
    })
      


def cartpage(request):
    user = request.user
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('cartpage') 
        
    if request.user.is_authenticated:
        cart = Cart.objects.filter(user=user)
        status = 'True'
        if not cart:
            status = 'False'
        return render(request,'blog/cart.html',{
            'cart': cart, 'status': status
        })
    else:
         form = AuthenticationForm()
         return render(request, 'blog/Login and Register/login.html', {'form': form})
    

# @login_required
# def cartpage(request):
#     user = request.user     
#     cart = Cart.objects.filter(user=user)
#     status = 'True'
#     if not cart:
#         status = 'False'
#     return render(request,'blog/cart.html',{
#         'cart': cart, 'status': status,'user':user
#     })
    
def getcart(request):
    status = 'False' 
    user = request.user   
    cart = Cart.objects.filter(user=user)
    if not cart:
        status = 'True'
    product = Products.objects.all()
    total_price = cart.aggregate(total = Sum(F('Cart_Price')*F('Cart_qty')))
    return JsonResponse({
        "cart": list(cart.values()),
        "product": list(product.values()),
        "total_price": total_price['total'],
        "status":status
    })



def addtocart(request,id):
    if request.user.is_authenticated:
        prod = get_object_or_404(Products,id=id)
        user = request.user
        prod.save()
        cart_product, created = Cart.objects.get_or_create(user = user, Cart_id = prod.id ,Cart_Name = prod.Product_Name, Cart_Price = prod.Product_Price, Cart_Image = prod.Product_Image, Cart_Status = 'True')
        cart_product.save()
        return redirect('cartpage')
    else:
        return redirect('cartpage')



def form(request):
    if request.method == 'POST':
        task=request.POST.get('task')
        print(task)
        new = Todo(task=task)
        new.save()
    myform = Todo.objects.all()
    return render(request,"blog/references/form.html",{
        'myform':myform
    })

def ajax(request):
    return render(request,"blog/references/ajax.html")

def getprofiles(request):
    profiles = Profile.objects.all()
    return JsonResponse({
        "profiles":list(profiles.values())
    })

@csrf_exempt
def addqty(request):
 user = request.user
 if request.method == "POST":
  id = request.POST.get('sid')
  # print(id)
  cart = Cart.objects.get(Cart_id=id,user=user)
  img = cart.Cart_Image.url
  cart.Cart_qty = cart.Cart_qty + 1
  cart.save()
  if cart.Cart_qty > 0:
         price = cart.Cart_qty * cart.Cart_Price
  else:
         price = 0      
  total_price = Cart.objects.aggregate(total = Sum(F('Cart_Price')*F('Cart_qty')))   
  cart_data = {"qty":cart.Cart_qty,'price': price, 'total_price': total_price['total'],'img':img}
  return JsonResponse(cart_data)

from django.db.models import Avg, Max, Min, Sum ,F

@csrf_exempt
def subqty(request):
 user = request.user
 if request.method == "POST":
  id = request.POST.get('sid')
  # print(id)
  cart = Cart.objects.get(Cart_id=id,user=user)
  img = cart.Cart_Image.url
  if cart.Cart_qty > 1:
     cart.Cart_qty = cart.Cart_qty - 1
     cart.save()
     if cart.Cart_qty > 0:
         price = cart.Cart_qty * cart.Cart_Price
     else:
         price = 0
  total_price = Cart.objects.aggregate(total = Sum(F('Cart_Price')*F('Cart_qty')))
  cart_data = {"qty":cart.Cart_qty,'price': price, 'total_price': total_price['total'],'img':img}
  return JsonResponse(cart_data)


@csrf_exempt
def removeitem(request):
        user = request.user
        id = request.POST.get('sid')
        qty = Cart.objects.get(Cart_id=id,user=user)
        prd = Products.objects.get(id=id)
        prd.Product_Cart_Status = 'False'
        prd.save()
        qty.delete()
        return JsonResponse({
            'qty': 'hi'
    })










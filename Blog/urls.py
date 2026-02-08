from django.urls import path

from . import views

urlpatterns = [
    path("", views.starting_page, name="starting-page"),
    path("posts/", views.posts, name="posts-page"),
    path("contact/", views.contact, name="contact-page"),
    path("thank-you/", views.thank_you, name="thank-you"),


    path("adminpage/", views.adminpage, name="adminpage"),


    path("login/", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),
    path("logoutuser/", views.logoutuser, name="logoutuser"),


    path("logincart/<id>", views.logincart, name="logincart"),    
    path("adminlogincart/", views.adminlogincart, name="adminlogincart"),
    
    
    path("editpost/", views.editpost, name="editpost"),
    path("editproduct/", views.editproduct, name="editproduct"),
    path("message/", views.message, name="message"),
    path("updatepost/<id>", views.updatepost, name="updatepost"),
    path("updateproduct/<id>", views.updateproduct, name="updateproduct"),
    path("deletepost/<id>", views.deletepost, name="deletepost"),
    path("deleteproduct/<id>", views.deleteproduct, name="deleteproduct"),
    path("addpost/", views.addpost, name="addpost"),
    path("addproduct/", views.addproduct, name="addproduct"),
    path("posts/<slug:slug>/", views.post_detail,
         name="post-detail-page"),  # /posts/my-first-post


    path("products/", views.products, name="products"),
    path("product/<id>", views.product, name="product"),
    path("cartpage/", views.cartpage, name="cartpage"),
    path("addtocart/<id>", views.addtocart, name="addtocart"),

    path("addqty/", views.addqty, name="addqty"),
    path("subqty/", views.subqty, name="subqty"),
    path("removeitem/", views.removeitem, name="removeitem"),


    path("form", views.form,name='form'),
    path("ajax", views.ajax,name='ajax'),
    path("getprofiles", views.getprofiles,name='getprofiles'),
    path("getcart", views.getcart,name='getcart')   
     
]
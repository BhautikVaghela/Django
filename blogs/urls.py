from django.urls import path 
from . import views

urlpatterns = [
    path("", views.home_page, name='home'),
    path("allblogs/", views.blogposts , name = "all-blogs"),
    # path("allblogs/<int:blog>/",views.blog_post_number),
    # path("allblogs/<str:blog>/",views.blog_post)
    path("allblogs/<slug:blog>/",views.blog_post,name ="blog-post")
]
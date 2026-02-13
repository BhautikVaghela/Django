from django.shortcuts import render
from django.http import Http404, HttpResponse ,HttpResponseNotFound, HttpResponseRedirect
from django.urls import reverse 
# from django.template.loader import render_to_string
# from datetime import date
from .models import Post 
from .form import CommentForm

blog_details = []  



# Create your views here.
def home_page(request):
    latest_blog = Post.objects.all().order_by("-date")[:2]
    # sorted_blog = sorted(blog_details, key = lambda post : post["date"], reverse = True)

    # latest_blog = sorted_blog[ : 2]
    return render(request, "blogs/index.html", {"latest_blogs": latest_blog})
    # res_data = render_to_string("blogs/index.html")
    # return HttpResponse(res_data)

def allblog(request):
    return HttpResponse("<h1>All blog post !!!</h1>") 

# def python_intro(request):
#     return HttpResponse("This is python intro blog post ")

# def django_basics(request):
#     return HttpResponse("This is django basics blog post ")

# def python_oops(request):
#     return HttpResponse("Object Oriented Programming in Python")


def blogposts(request):
    blog_details = Post.objects.all()
    return render(request, "blogs/allpost.html",{"blogs":blog_details})

 

# def process_blog_name(blog):
#     blog_list = blog.split("-") 
#     return " ".join(blog_list).title()


def blog_post(request, blog):
    
    post_data = Post.objects.get(slug=blog)
    tag_caption = post_data.tag.all()
    all_comments = post_data.comments.all().order_by("-id")
    
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post_data
            comment.save()
            return HttpResponseRedirect(reverse("blog-post", args=[blog]))
        return render(request, "blogs/post.html", {"post": post_data, "tags": tag_caption, "comment_form": form , "comments" : all_comments})
    else:
        form_data = CommentForm()
        return render(request, "blogs/post.html", {"post": post_data, "tags": tag_caption, "comment_form": form_data,  "comments" : all_comments}) 
    
    # return HttpResponse(res)

# def blog_post_number(request, blog):
#     return HttpResponse(blog )
from django.db import models

class Author(models.Model):
    first_name = models.CharField(max_length = 100)
    last_name = models.CharField(max_length = 100)
    email_addr = models.EmailField() 

    def __str__(self):
        return self.first_name + " " +self.last_name


class Tag(models.Model):
    caption = models.CharField(max_length = 20)

    def __str__(self):
        return self.caption


class Post(models.Model) :
    title = models.CharField(max_length = 100)
    preview = models.CharField(max_length = 250)
    content = models.TextField()
    date = models.DateField(auto_now_add= True, editable= False) 
    slug = models.SlugField(unique = True)
    image = models.CharField(max_length = 50 )
    author = models.ForeignKey(Author, on_delete=models.SET_NULL, null = True)
    tag = models.ManyToManyField(Tag)

    def __str__(self):
        return self.title 

class Comment(models.Model):
    user_name = models.CharField(max_length=100)
    user_email = models.EmailField()
    comment_text = models.TextField(max_length=500)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
    
    def __str__(self):
        return f"Comment by {self.user_name} on {self.post.title}"





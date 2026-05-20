from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Post

# Login view
def login_user(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("post_list")
        else:
            return render(request, "login.html", {"error": "Invalidusername or password"})
    return render(request, "login.html")


# Logout view
def logout_user(request):
    logout(request)
    return redirect("login")


# Show posts
@login_required(login_url="login")
def post_list(request):
    posts = Post.objects.filter(author=request.user)
    return render(request, "posts.html", {"posts": posts})


# Add post
@login_required(login_url="login")
def add_post(request):
    if request.method == "POST":
        title = request.POST.get("title")
        content = request.POST.get("content")

        Post.objects.create(title=title, content=content, author=request.user)
        return redirect("post_list")
    
    return render(request, "add_post.html")



# Edit post
@login_required(login_url="login")
def edit_post(request, id):
    post = Post.objects.get(id=id)

    if post.author != request.user:
        return redirect("post_list")
    
    if request.method == "POST":
        post.title = request.POST.get("title")
        post.content = request.POST.get("content")
        post.save()
        return redirect("post_list")
    
    return render(request, "edit_post.html", {"post":post})


# Delete post
@login_required(login_url="login")
def delete_post(request, id):
    post = Post.objects.get(id=id)

    if post.author == request.user:
        post.delete()

    return redirect("post_list")


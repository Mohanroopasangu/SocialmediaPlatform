from django.shortcuts import render, redirect
from .models import Post, Comment, Like, Follow
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

def home(request):
    if not request.user.is_authenticated:
        return redirect('/login/')

    user = request.user

    if request.method == "POST":
        if "post_btn" in request.POST:
            content = request.POST.get('content')
            Post.objects.create(user=user, content=content)

        elif "comment_btn" in request.POST:
            text = request.POST.get('comment')
            post_id = request.POST.get('post_id')
            post = Post.objects.get(id=post_id)
            Comment.objects.create(post=post, user=user, text=text)

        elif "like_btn" in request.POST:
            post_id = request.POST.get('post_id')
            post = Post.objects.get(id=post_id)
            Like.objects.get_or_create(post=post, user=user)

        elif "follow_btn" in request.POST:
            target_id = request.POST.get('target_id')
            target_user = User.objects.get(id=target_id)
            Follow.objects.get_or_create(follower=user, following=target_user)

        return redirect('/')

    posts = Post.objects.all()
    comments = Comment.objects.all()
    likes = Like.objects.all()
    users = User.objects.exclude(id=user.id)
    follows = Follow.objects.all()

    return render(request, 'home.html', {
        'posts': posts,
        'comments': comments,
        'likes': likes,
        'users': users,
        'follows': follows
    })


def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        User.objects.create_user(username=username, password=password)
        return redirect('/login/')
    return render(request, 'register.html')


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            return redirect('/')
    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('/login/')
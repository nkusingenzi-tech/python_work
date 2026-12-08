from django.contrib.auth.models import User
from django.db.models import Count, F
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PostForm, TagForm
from .models import Post, Tag, profile


def hello(request):
    return render(request, "myapp/hello.html")


def user_list(request):
    users = User.objects.annotate(
        profile_pk=F("profile__pk"),
        post_count=Count("profile__posts", distinct=True),
    ).order_by("username")
    return render(request, "myapp/user_list.html", {"users": users})


def _profile_for_user(user_id):
    user = get_object_or_404(User, pk=user_id)
    return get_object_or_404(profile.objects.select_related("user"), user=user)


def post_list(request):
    posts = Post.objects.select_related("profile__user").prefetch_related("tags")
    return render(request, "myapp/post_list.html", {"posts": posts})


def profile_posts(request, profile_id):
    author = get_object_or_404(profile.objects.select_related("user"), pk=profile_id)
    return _render_user_posts(request, author)


def user_posts(request, user_id):
    return _render_user_posts(request, _profile_for_user(user_id))


def _render_user_posts(request, author):
    posts = author.posts.prefetch_related("tags")
    return render(request, "myapp/profile_posts.html", {"author": author, "posts": posts})


def post_detail(request, pk):
    post = get_object_or_404(
        Post.objects.select_related("profile__user").prefetch_related("tags"), pk=pk
    )
    return render(request, "myapp/post_detail.html", {"post": post})


def post_create(request, profile_id=None, user_id=None):
    author = (
        _profile_for_user(user_id)
        if user_id is not None
        else get_object_or_404(profile.objects.select_related("user"), pk=profile_id)
    )
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.profile = author
            post.save()
            form.save_m2m()
            return redirect("post_detail", pk=post.pk)
    else:
        form = PostForm()
    return render(request, "myapp/post_form.html", {"form": form, "author": author})


def post_update(request, pk):
    post = get_object_or_404(Post.objects.select_related("profile__user"), pk=pk)
    if request.method == "POST":
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect("post_detail", pk=post.pk)
    else:
        form = PostForm(instance=post)
    return render(
        request,
        "myapp/post_form.html",
        {"form": form, "author": post.profile, "action": "Update"},
    )


def post_delete(request, pk):
    post = get_object_or_404(Post.objects.select_related("profile__user"), pk=pk)
    if request.method == "POST":
        user_id = post.profile.user_id
        post.delete()
        return redirect("user_posts", user_id=user_id)
    return render(request, "myapp/post_delete.html", {"post": post})


def tag_list(request):
    tags = Tag.objects.all().prefetch_related("posts")
    return render(request, "myapp/tag_list.html", {"tags": tags})


def tag_create(request):
    if request.method == "POST":
        form = TagForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("tag_list")
    else:
        form = TagForm()
    return render(request, "myapp/tag_form.html", {"form": form})


def tag_detail(request, pk):
    tag = get_object_or_404(Tag, pk=pk)
    posts = tag.posts.select_related("profile__user").prefetch_related("tags")
    return render(request, "myapp/tag_detail.html", {"tag": tag, "posts": posts})

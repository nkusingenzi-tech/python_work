from django.urls import path
from myapp import views

urlpatterns = [
    path("", views.hello, name="home"),
    path("hello/", views.hello, name="hello"),
    path("users/", views.user_list, name="user_list"),
    path("users/<int:user_id>/posts/", views.user_posts, name="user_posts"),
    path("users/<int:user_id>/posts/add/", views.post_create, name="post_create"),
    path("posts/", views.post_list, name="post_list"),
    path("posts/<int:pk>/", views.post_detail, name="post_detail"),
    path("posts/<int:pk>/update/", views.post_update, name="post_update"),
    path("posts/<int:pk>/delete/", views.post_delete, name="post_delete"),
    path("profiles/<int:profile_id>/posts/", views.profile_posts, name="profile_posts"),
    path("profiles/<int:profile_id>/posts/add/", views.post_create, name="profile_post_create"),
    path("tags/", views.tag_list, name="tag_list"),
    path("tags/add/", views.tag_create, name="tag_create"),
    path("tags/<int:pk>/", views.tag_detail, name="tag_detail"),
]

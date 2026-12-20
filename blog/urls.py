from django.urls import path

from blog.views import PostListView, PostDetailView, PostUpdateView, PostDeleteView, PostCreateView
from blog.apps import BlogConfig


app_name = BlogConfig.name


urlpatterns = [
    path("", PostListView.as_view(), name="post_list"),
    path("posts/<int:pk>/", PostDetailView.as_view(), name="post_detail"),
    path(
        "posts/<int:pk>/update", PostUpdateView.as_view(), name="post_update"
    ),
    path(
        "posts/<int:pk>/delete", PostDeleteView.as_view(), name="post_delete"
    ),
    path("posts/create/", PostCreateView.as_view(), name="post_create"),
]

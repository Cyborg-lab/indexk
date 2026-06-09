from django.urls import path
from .views import index, CreatePostView, LikeView, CommentView
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path("", index, name="index"),

    path("create/", CreatePostView.as_view(), name="create_post"),
    path("like/<int:post_id>/", LikeView.as_view(), name="like"),
    path("comment/<int:post_id>/", CommentView.as_view(), name="comment"),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
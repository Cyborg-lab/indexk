from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin

from .models import Post, Like, Comment


# 🏠 FEED
def index(request):
    if not request.user.is_authenticated:
        return redirect("login")

    posts = Post.objects.all().order_by("-created_at")

    return render(request, "index.html", {
        "posts": posts
    })


# 📸 POST CREATE
class CreatePostView(LoginRequiredMixin, View):
    login_url = "login"

    def get(self, request):
        return render(request, "create_post.html")

    def post(self, request):
        image = request.FILES.get("image")
        caption = request.POST.get("caption")

        if not image:
            return render(request, "create_post.html", {
                "error": "Rasm majburiy"
            })

        post = Post.objects.create(
            user=request.user,
            caption=caption
        )

        # agar PostImage ishlatayotgan bo‘lsang
        post.images.create(image=image)

        return redirect("index")


# ❤️ LIKE
class LikeView(LoginRequiredMixin, View):
    login_url = "login"

    def post(self, request, post_id):
        post = get_object_or_404(Post, id=post_id)

        like = Like.objects.filter(user=request.user, post=post)

        if like.exists():
            like.delete()
        else:
            Like.objects.create(user=request.user, post=post)

        return redirect("index")


# 💬 COMMENT
class CommentView(LoginRequiredMixin, View):
    login_url = "login"

    def post(self, request, post_id):
        post = get_object_or_404(Post, id=post_id)
        text = request.POST.get("text")

        if text:
            Comment.objects.create(
                user=request.user,
                post=post,
                text=text
            )

        return redirect("index")
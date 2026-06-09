from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.models import User
from django.contrib.auth.mixins import LoginRequiredMixin

from insta.models import Post, Follow


# 🔐 LOGIN
class LoginView(View):
    def get(self, request):
        return render(request, "login.html")

    def post(self, request):
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("index")

        return render(request, "login.html", {
            "error": "Login yoki parol noto‘g‘ri"
        })


# 📝 REGISTER
class RegisterView(View):
    def get(self, request):
        return render(request, "register.html")

    def post(self, request):
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if not username or not email or not password:
            return render(request, "register.html", {
                "error": "Hamma maydonni to‘ldiring"
            })

        if User.objects.filter(username=username).exists():
            return render(request, "register.html", {
                "error": "Username band"
            })

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        login(request, user)
        return redirect("index")


# 🚪 LOGOUT
class LogoutView(View):
    def get(self, request):
        logout(request)
        return redirect("login")


# 👤 PROFILE
class ProfileView(View):
    def get(self, request, username):
        user = get_object_or_404(User, username=username)
        posts = Post.objects.filter(user=user).order_by("-created_at")

        is_following = False
        if request.user.is_authenticated:
            is_following = Follow.objects.filter(
                follower=request.user,
                following=user
            ).exists()

        return render(request, "profile.html", {
            "profile_user": user,
            "posts": posts,
            "is_following": is_following
        })


# ➕ FOLLOW / UNFOLLOW
class FollowView(LoginRequiredMixin, View):
    login_url = "login"

    def post(self, request, username):
        target_user = get_object_or_404(User, username=username)

        if target_user == request.user:
            return redirect("profile", username=username)

        follow = Follow.objects.filter(
            follower=request.user,
            following=target_user
        )

        if follow.exists():
            follow.delete()
        else:
            Follow.objects.create(
                follower=request.user,
                following=target_user
            )

        return redirect("profile", username=username)
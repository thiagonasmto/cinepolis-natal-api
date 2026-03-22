from django.urls import path
from .views.auth_views import RegisterView
from .views.profile_views import ProfileView
from .views.login_views import CustomTokenObtainPairView
from .views.refresh_token_views import CustomTokenRefreshView

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register_user"),
    path("login/", CustomTokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("refresh/", CustomTokenRefreshView.as_view(), name="token_refresh"),
    path("profile/", ProfileView.as_view(), name="return_user"),
]
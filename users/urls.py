from django.urls import path
from .views import RegisterView, UserListView, CustomTokenObtainPairView, CustomTokenRefreshView,MeView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('list/', UserListView.as_view(), name='user-list'),
    path('login/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', CustomTokenRefreshView.as_view(), name='token_refresh'),
    path("me/", MeView.as_view(), name="me"),
]

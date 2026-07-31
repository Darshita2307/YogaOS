from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from .views import (
    StudentRegisterView,
    TeacherRegisterView,
    MeView,
)

urlpatterns = [
    path(
        "register/student/",
        StudentRegisterView.as_view(),
        name="student-register",
    ),
    path(
        "register/teacher/",
        TeacherRegisterView.as_view(),
        name="teacher-register",
    ),
    path(
        "login/",
        TokenObtainPairView.as_view(),
        name="login",
    ),
    path(
        "refresh/",
        TokenRefreshView.as_view(),
        name="refresh",
    ),
    path(
        "me/",
        MeView.as_view(),
        name="me",
    ),
]
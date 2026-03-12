from django.urls import path
from .views import create_user,authenticate_user,get_users,update_email,delete_user
urlpatterns = [
    path("create/",create_user),
    path("authenticate/",authenticate_user),
    path("get_users/",get_users),
    path("update_email/",update_email),
    path("delete_user/",delete_user)
]

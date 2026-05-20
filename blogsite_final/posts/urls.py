from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name="post_list"),
    path('add/', views.add_post, name="add_post"),
    path('edit/<int:id>/', views.edit_post, name="edit_post"),
    path('delete/<int:id>/', views.delete_post, name="delete_post"),
    path('login/', views.login_user, name="login"),
    path('logout/', views.logout_user, name="logout"),
]
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="home"),
    path('single/', views.single, name="single"),
    path('demo/', views.demo, name="demo"),
    path('archives/', views.archives, name="archives"),
    path('blog/', views.blog, name="blog"),
    path('page/', views.page, name="page"),
]
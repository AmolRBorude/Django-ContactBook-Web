from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.loginView, name='login'),
    path('index/', views.indexView, name="index"),
    path('logout/',views.logoutView, name='logout'),
    path('register/', views.registerView, name="register"),
    path('create/',views.create, name='create'),
    path('details/<int:pk>/',views.contactBookDetail, name='contactBookDetail'),
    path("search/<str:search_term>/", views.search, name="search"),
]

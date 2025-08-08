from django.urls import path
from game_page import views
urlpatterns = [
    # path('',home_view, name='home'),
    path('search/', views.search_view, name='search'),
    path('games/<slug:slug>', views.GameDetailView.as_view(), name='game_detail'),
    path('category/<slug:slug>/', views.CategoryGameView.as_view(),name='category_games'),
    path('user_form/', views.user_form_view,name='user_form'),
    path('login/', views.profile_login_view, name='profile_login'),
    path('logout/', views.profile_logout_view, name='profile_logout'),
    path('categories/', views.CategoryView.as_view(), name='categories'),
    path('game_list/', views.GameListView.as_view(),name='game_list'),
    path('', views.HomeListView.as_view(),name='home')
]
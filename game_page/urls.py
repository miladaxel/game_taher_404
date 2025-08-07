from django.urls import path
from .views import home_view, search_view, game_detail, category_game, user_form_view, profile_login_view, profile_logout_view,categories,game_list

urlpatterns = [
    path('',home_view, name='home'),
    path('search/',search_view, name='search'),
    path('games/<slug:slug>',game_detail, name='game_detail'),
    path('category/<slug:slug>/',category_game,name='category_games'),
    path('user_form/',user_form_view,name='user_form'),
    path('login/', profile_login_view, name='profile_login'),
    path('logout/',profile_logout_view, name='profile_logout'),
    path('categories/',categories, name='categories'),
    path('game_list/',game_list,name='game_list')
]
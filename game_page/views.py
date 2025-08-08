from django.shortcuts import render, get_object_or_404, redirect

from django.views.generic import ListView, DetailView
from .filter import GameFilter
from .forms import ProfileUserForm, ProfileLoginForm
from .models import Game, Category, Comments, ProfileUser, GameScore


# def home_view(request):
#     games = Game.objects.all()
#     categories = Category.objects.all()
#     return render(request, 'game_page/index.html.', {'games': games, 'categories': categories})


class HomeListView(ListView):
    model = Game
    context_object_name = 'games'
    template_name = 'game_page/index.html'

# def categories(request):
#     categories = Category.objects.all()
#     return render(request, 'game_page/categories.html', {'categories': categories})

class CategoryView(ListView):
    model = Category
    template_name = 'game_page/categories.html'
    context_object_name = 'categories'

# def game_list(request):
#     games = Game.objects.all()
#     game_filter = GameFilter(request.GET, queryset=games)
#     return render(request, 'game_page/game_list.html', {'games': games, 'filter': game_filter})


class GameListView(ListView):
    model = Game
    template_name = 'game_page/game_list.html'
    context_object_name = 'games'

    def get_queryset(self):
        self.filter = GameFilter(self.request.GET, queryset=super().get_queryset())
        return self.filter.qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filter'] = self.filter
        context['all_games'] = super().get_queryset()
        return context

def search_view(request):
    query = request.GET.get('q')
    print(query)
    results = list(Game.objects.filter(title__icontains=query) if query else [])
    print(results)
    return render(request, 'game_page/search_result.html', {'results': results, 'query': query})


def game_detail(request, slug):
    game = get_object_or_404(Game, slug=slug)
    category = game.categories
    comments = Comments.objects.filter(game=game, parent__isnull=True).order_by('-created_at')

    profile_id = request.session.get('profile_id')
    user = ProfileUser.objects.filter(id=profile_id).first()
# in bakhsh behtare to forms.py bashe
    if request.method == 'POST' and user :
        content = request.POST.get('content', '').strip()
        parent_id = request.POST.get('parent_id')
        receiver_id = request.POST.get('receiver_id')
        user_score = request.POST.get('user_score')

        if content and content.strip() != " ":
            # user = get_object_or_404(ProfileUser, id=profile_id)
            parent = Comments.objects.filter(id=parent_id).first() if parent_id else None
            receiver = ProfileUser.objects.filter(id=receiver_id).first() if receiver_id else None


            Comments.objects.create(user=user, game=game, content=content, parent=parent, receiever=receiver)

        if user_score and user_score.isdigit():
           score = int(user_score)
           if 1 <= score <= 5:
               GameScore.objects.update_or_create(user=user, game=game, defaults={'score': score})
           return redirect('game_detail', slug=slug)
    return render(request, 'game_page/game_detail.html',
                  {'game': game, 'category': category, 'comments': comments, 'average_score': game.average_score(), 'score_count': game.score_count()})


class GameDetailView(DetailView):
    model = Game
    template_name = 'game_page/game_detail.html'
    context_object_name = 'game'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        game = self.get_object()
        context['category'] =game.categories
        context['comments'] = Comments.objects.filter(game=game, parent__isnull=True).order_by('-created_at')
        context['average_score'] = game.average_score()
        context['score_count'] = game.score_count()
        return context



# def category_game(request, slug):
#     category = get_object_or_404(Category, slug=slug)
#     games = category.games.all()
#     return render(request, 'game_page/category_games.html', {'category': category, 'games': games})


class CategoryGameView(ListView):
    model = Game
    template_name = 'game_page/category_games.html'
    context_object_name = 'games'

    def get_queryset(self):
        self.category = get_object_or_404(Category, slug=self.kwargs['slug'])
        return Game.objects.filter(categories=self.category).distinct()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['category'] =self.category
        return context
def user_form_view(request):
    if request.method == 'POST':
        form = ProfileUserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
        else:
            print(form.errors)
    else:
        form = ProfileUserForm()
    return render(request,'game_page/user_form.html',{'form': form})

def profile_login_view(request):
    if request.method == 'POST':
        form = ProfileLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password =form.cleaned_data['password']
            try:
                user = ProfileUser.objects.get(username=username, password=password)
                request.session['profile_id'] = user.id
                request.session['profile_username'] = user.username
                return redirect('home')
            except ProfileUser.DoesNotExist :
                form.add_error(None, 'username or password are wrong')
    else:
        form = ProfileLoginForm()
    return render(request, 'game_page/login.html', {'form': form})


def profile_logout_view(request):
    request.session.flush()
    return redirect('home')

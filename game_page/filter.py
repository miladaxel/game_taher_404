import django_filters
from .models import Game, Category
from django.db.models import Q
from django import forms
from datetime import datetime
from django.db.models import Avg


class GameFilter(django_filters.FilterSet):
    YEARS = [(y, str(y)) for y in range(1950, datetime.now().year + 1)]
    games = Game.objects.annotate(avg_score=Avg('scores__score')).filter(avg_score__gt=0)

    min_Score = django_filters.NumberFilter(
        label='min_score',
        method='filter_min_score')

    # تعریف سال انتشار چون تو مدل یا روز و ماه تبت کردیم
    release_year = django_filters.ChoiceFilter(
        field_name='release_date',
        method='filter_by_year',
        choices=YEARS,
        label='release_year'
    )
    categories = django_filters.ModelMultipleChoiceFilter(
        queryset=Category.objects.all(),
        method='filter_by_categories',

        widget=forms.CheckboxSelectMultiple,
        label='categories'
    )

    category_logic = django_filters.ChoiceFilter(
        label='logic_filter',
        choices=[('or', ('OR')), ('and', 'AND')],
        empty_label=None,
        method='dummy_filter'
    )

    def filter_min_score(self, queryset, name, value):
        return queryset.annotate(avg_score=Avg('scores__score')).filter(avg_score__gte=value)

    def dummy_filter(self, queryset, name, value):
        return queryset

    # تابعی که فقط سال رو دریافت کنه و فیلتر کنه
    def filter_by_year(self, queryset, name, value):
        if value:
            return queryset.filter(release_date__year=value)
        return queryset

    def filter_by_categories(self, queryset, name, value):
        logic = self.data.get('category_logic')
        if value:
            if logic == 'and':
                for category in value:
                    queryset = queryset.filter(categories=category)
                return queryset.distinct()
            else:
                q = Q()
                for category in value:
                    q |= Q(categories=category)
                return queryset.filter(q).distinct()
        return queryset

    class Meta:
        model = Game
        fields = {
            'size': ['lte', 'gte'],
            'score': ['gte', 'lte'],
        }

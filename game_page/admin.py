from django.contrib import admin
from .models import Game, Category, ProfileUser, Comments
from django import forms
from .forms import CommentInlineForm


class CommentInline(admin.TabularInline):
    model = Comments
    form = CommentInlineForm
    extra = 1



class GaameAdmin(admin.ModelAdmin):
    filter_horizontal = ('categories',)
    inlines = [CommentInline]
    list_filter = ('categories',)
    search_fields = ('title',)

class ReplyInline(admin.TabularInline):
    model = Comments
    fk_name = 'parent'
    extra = 0
    verbose_name = 'ریبلای'
    verbose_name_plural = 'ریبلای ها'
    fields = ('user', 'receiever', 'content', 'created_at')
    readonly_fields = ('created_at',)
    show_change_link = True

# @admin.register(Comments)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('__str__' ,'user', 'receiever',  'created_at')
    list_filter = ('created_at', 'user')
    search_fields = ('content', 'user__username', 'receiever__username')
    inlines = [ReplyInline]
    readonly_fields = ('created_at',)

    def get_queryset(self, request):
        return super().get_queryset(request).filter(parent__isnull=True)



admin.site.register(Game, GaameAdmin)
admin.site.register(Category)
admin.site.register(ProfileUser)
admin.site.register(Comments, CommentAdmin)


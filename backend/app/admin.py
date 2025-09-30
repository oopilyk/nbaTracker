from django.contrib import admin
from app.dbmodels.models import Team, Player, Game, Shot, Pass, Turnover


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ('team_id', 'name')
    search_fields = ('name',)


@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ('player_id', 'name', 'team')
    list_filter = ('team',)
    search_fields = ('name',)


@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ('game_id', 'date')
    list_filter = ('date',)


@admin.register(Shot)
class ShotAdmin(admin.ModelAdmin):
    list_display = ('shot_id', 'player', 'points', 'action_type')
    list_filter = ('action_type', 'points')
    search_fields = ('player__name',)


@admin.register(Pass)
class PassAdmin(admin.ModelAdmin):
    list_display = ('pass_id', 'player', 'completed_pass', 'action_type')
    list_filter = ('action_type', 'completed_pass')
    search_fields = ('player__name',)


@admin.register(Turnover)
class TurnoverAdmin(admin.ModelAdmin):
    list_display = ('turnover_id', 'player', 'action_type')
    list_filter = ('action_type',)
    search_fields = ('player__name',)

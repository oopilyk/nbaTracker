import os
import sys
import json
import django
from datetime import datetime

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'app.settings')
django.setup()

from app.dbmodels.models import Team, Player, Game, Shot, Pass, Turnover


def load_teams():
    print("Loading teams...")
    
    with open('../raw_data/teams.json', 'r') as f:
        teams_data = json.load(f)
    
    for team_data in teams_data:
        team, created = Team.objects.get_or_create(
            team_id=team_data['team_id'],
            defaults={'name': team_data['name']}
        )
        if created:
            print(f"Created team: {team.name}")
    
    print(f"Total teams: {Team.objects.count()}")


def load_games():
    print("Loading games...")
    
    with open('../raw_data/games.json', 'r') as f:
        games_data = json.load(f)
    
    for game_data in games_data:
        date_obj = datetime.strptime(game_data['date'], '%Y-%m-%d').date()
        
        game, created = Game.objects.get_or_create(
            game_id=game_data['id'],
            defaults={'date': date_obj}
        )
        if created:
            print(f"Created game: {game.game_id}")
    
    print(f"Total games: {Game.objects.count()}")


def load_players():
    print("Loading players...")
    
    with open('../raw_data/players.json', 'r') as f:
        players_data = json.load(f)
    
    for player_data in players_data:
        try:
            team = Team.objects.get(team_id=player_data['team_id'])
        except Team.DoesNotExist:
            print(f"Team {player_data['team_id']} not found")
            continue
        
        player, created = Player.objects.get_or_create(
            player_id=player_data['player_id'],
            defaults={
                'name': player_data['name'],
                'team': team
            }
        )
        if created:
            print(f"Created player: {player.name}")
    
    print(f"Total players: {Player.objects.count()}")


def load_shots():
    print("Loading shots...")
    
    with open('../raw_data/players.json', 'r') as f:
        players_data = json.load(f)
    
    shot_count = 0
    for player_data in players_data:
        try:
            player = Player.objects.get(player_id=player_data['player_id'])
        except Player.DoesNotExist:
            continue
        
        for shot_data in player_data.get('shots', []):
            try:
                game = Game.objects.get(game_id=shot_data['game_id'])
            except Game.DoesNotExist:
                continue
            
            shot, created = Shot.objects.get_or_create(
                shot_id=shot_data['id'],
                defaults={
                    'player': player,
                    'game': game,
                    'points': shot_data['points'],
                    'shooting_foul_drawn': shot_data['shooting_foul_drawn'],
                    'shot_loc_x': shot_data['shot_loc_x'],
                    'shot_loc_y': shot_data['shot_loc_y'],
                    'action_type': shot_data['action_type']
                }
            )
            if created:
                shot_count += 1
    
    print(f"Created {shot_count} shots")


def load_passes():
    print("Loading passes...")
    
    with open('../raw_data/players.json', 'r') as f:
        players_data = json.load(f)
    
    pass_count = 0
    for player_data in players_data:
        try:
            player = Player.objects.get(player_id=player_data['player_id'])
        except Player.DoesNotExist:
            continue
        
        for pass_data in player_data.get('passes', []):
            try:
                game = Game.objects.get(game_id=pass_data['game_id'])
            except Game.DoesNotExist:
                continue
            
            pass_obj, created = Pass.objects.get_or_create(
                pass_id=pass_data['id'],
                defaults={
                    'player': player,
                    'game': game,
                    'completed_pass': pass_data['completed_pass'],
                    'potential_assist': pass_data['potential_assist'],
                    'turnover': pass_data['turnover'],
                    'ball_start_loc_x': pass_data['ball_start_loc_x'],
                    'ball_start_loc_y': pass_data['ball_start_loc_y'],
                    'ball_end_loc_x': pass_data['ball_end_loc_x'],
                    'ball_end_loc_y': pass_data['ball_end_loc_y'],
                    'action_type': pass_data['action_type']
                }
            )
            if created:
                pass_count += 1
    
    print(f"Created {pass_count} passes")


def load_turnovers():
    print("Loading turnovers...")
    
    with open('../raw_data/players.json', 'r') as f:
        players_data = json.load(f)
    
    turnover_count = 0
    for player_data in players_data:
        try:
            player = Player.objects.get(player_id=player_data['player_id'])
        except Player.DoesNotExist:
            continue
        
        for turnover_data in player_data.get('turnovers', []):
            try:
                game = Game.objects.get(game_id=turnover_data['game_id'])
            except Game.DoesNotExist:
                continue
            
            turnover, created = Turnover.objects.get_or_create(
                turnover_id=turnover_data['id'],
                defaults={
                    'player': player,
                    'game': game,
                    'tov_loc_x': turnover_data['tov_loc_x'],
                    'tov_loc_y': turnover_data['tov_loc_y'],
                    'action_type': turnover_data['action_type']
                }
            )
            if created:
                turnover_count += 1
    
    print(f"Created {turnover_count} turnovers")


def main():
    print("Loading basketball data...")
    
    load_teams()
    load_games()
    load_players()
    load_shots()
    load_passes()
    load_turnovers()
    
    print("\nDone! Database summary:")
    print(f"Teams: {Team.objects.count()}")
    print(f"Players: {Player.objects.count()}")
    print(f"Games: {Game.objects.count()}")
    print(f"Shots: {Shot.objects.count()}")
    print(f"Passes: {Pass.objects.count()}")
    print(f"Turnovers: {Turnover.objects.count()}")


if __name__ == '__main__':
    main()

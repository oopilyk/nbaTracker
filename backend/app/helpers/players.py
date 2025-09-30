from django.db.models import Count, Sum
from app.dbmodels.models import Player, Shot, Pass, Turnover


def get_player_summary_stats(player_id: str):
    try:
        player = Player.objects.get(player_id=int(player_id))
    except Player.DoesNotExist:
        return {"error": "Player not found"}
    
    # Get all shots, passes, and turnovers for this player
    shots = Shot.objects.filter(player=player)
    passes = Pass.objects.filter(player=player)
    turnovers = Turnover.objects.filter(player=player)
    
    # Calculate totals
    total_points = shots.aggregate(Sum('points'))['points__sum'] or 0
    total_shot_attempts = shots.count()
    total_passes = passes.count()
    total_potential_assists = passes.filter(potential_assist=True).count()
    total_turnovers = turnovers.count()
    total_passing_turnovers = passes.filter(turnover=True).count()
    
    # Count actions by type
    pick_and_roll_count = (shots.filter(action_type='pickAndRoll').count() + 
                          passes.filter(action_type='pickAndRoll').count() + 
                          turnovers.filter(action_type='pickAndRoll').count())
    
    isolation_count = (shots.filter(action_type='isolation').count() + 
                      passes.filter(action_type='isolation').count() + 
                      turnovers.filter(action_type='isolation').count())
    
    post_up_count = (shots.filter(action_type='postUp').count() + 
                    passes.filter(action_type='postUp').count() + 
                    turnovers.filter(action_type='postUp').count())
    
    off_ball_screen_count = (shots.filter(action_type='offBallScreen').count() + 
                           passes.filter(action_type='offBallScreen').count() + 
                           turnovers.filter(action_type='offBallScreen').count())
    
    # Build response structure
    response = {
        "name": player.name,
        "playerID": player.player_id,
        "totalShotAttempts": total_shot_attempts,
        "totalPoints": total_points,
        "totalPasses": total_passes,
        "totalPotentialAssists": total_potential_assists,
        "totalTurnovers": total_turnovers,
        "totalPassingTurnovers": total_passing_turnovers,
        "pickAndRollCount": pick_and_roll_count,
        "isolationCount": isolation_count,
        "postUpCount": post_up_count,
        "offBallScreenCount": off_ball_screen_count,
    }
    
    # Add action type breakdowns
    for action_type, key in [
        ('pickAndRoll', 'pickAndRoll'),
        ('isolation', 'isolation'), 
        ('postUp', 'postUp'),
        ('offBallScreen', 'offBallScreen')
    ]:
        action_shots = shots.filter(action_type=action_type)
        action_passes = passes.filter(action_type=action_type)
        action_turnovers = turnovers.filter(action_type=action_type)
        
        response[key] = {
            "totalShotAttempts": action_shots.count(),
            "totalPoints": action_shots.aggregate(Sum('points'))['points__sum'] or 0,
            "totalPasses": action_passes.count(),
            "totalPotentialAssists": action_passes.filter(potential_assist=True).count(),
            "totalTurnovers": action_turnovers.count(),
            "totalPassingTurnovers": action_passes.filter(turnover=True).count(),
            "shots": [
                {
                    "loc": [shot.shot_loc_x, shot.shot_loc_y],
                    "points": shot.points
                }
                for shot in action_shots
            ],
            "passes": [
                {
                    "startLoc": [pass_obj.ball_start_loc_x, pass_obj.ball_start_loc_y],
                    "endLoc": [pass_obj.ball_end_loc_x, pass_obj.ball_end_loc_y],
                    "isCompleted": pass_obj.completed_pass,
                    "isPotentialAssist": pass_obj.potential_assist,
                    "isTurnover": pass_obj.turnover
                }
                for pass_obj in action_passes
            ],
            "turnovers": [
                {
                    "loc": [turnover.tov_loc_x, turnover.tov_loc_y]
                }
                for turnover in action_turnovers
            ]
        }
    
    return response


def get_ranks(player_id: str, player_summary: dict):
    # Get all players for ranking
    all_players = Player.objects.all()
    
    # Calculate stats for all players to determine ranks
    player_stats = []
    for p in all_players:
        shots = Shot.objects.filter(player=p)
        passes = Pass.objects.filter(player=p)
        turnovers = Turnover.objects.filter(player=p)
        
        stats = {
            'player_id': p.player_id,
            'totalPoints': shots.aggregate(Sum('points'))['points__sum'] or 0,
            'totalShotAttempts': shots.count(),
            'totalPasses': passes.count(),
            'totalPotentialAssists': passes.filter(potential_assist=True).count(),
            'totalTurnovers': turnovers.count(),
            'totalPassingTurnovers': passes.filter(turnover=True).count(),
            'pickAndRollCount': (shots.filter(action_type='pickAndRoll').count() + 
                               passes.filter(action_type='pickAndRoll').count() + 
                               turnovers.filter(action_type='pickAndRoll').count()),
            'isolationCount': (shots.filter(action_type='isolation').count() + 
                             passes.filter(action_type='isolation').count() + 
                             turnovers.filter(action_type='isolation').count()),
            'postUpCount': (shots.filter(action_type='postUp').count() + 
                          passes.filter(action_type='postUp').count() + 
                          turnovers.filter(action_type='postUp').count()),
            'offBallScreenCount': (shots.filter(action_type='offBallScreen').count() + 
                                 passes.filter(action_type='offBallScreen').count() + 
                                 turnovers.filter(action_type='offBallScreen').count()),
        }
        player_stats.append(stats)
    
    # Calculate ranks (1 = best, higher number = worse)
    current_player_id = int(player_id)
    
    def get_rank(stat_name, reverse=True):
        sorted_stats = sorted(player_stats, key=lambda x: x[stat_name], reverse=reverse)
        for i, stats in enumerate(sorted_stats):
            if stats['player_id'] == current_player_id:
                return i + 1
        return len(player_stats)
    
    return {
        "totalShotAttemptsRank": get_rank('totalShotAttempts'),
        "totalPointsRank": get_rank('totalPoints'),
        "totalPassesRank": get_rank('totalPasses'),
        "totalPotentialAssistsRank": get_rank('totalPotentialAssists'),
        "totalTurnoversRank": get_rank('totalTurnovers', reverse=False),  # Lower is better
        "totalPassingTurnoversRank": get_rank('totalPassingTurnovers', reverse=False),  # Lower is better
        'pickAndRollCountRank': get_rank('pickAndRollCount'),
        'isolationCountRank': get_rank('isolationCount'),
        'postUpCountRank': get_rank('postUpCount'),
        'offBallScreenCountRank': get_rank('offBallScreenCount'),
    }

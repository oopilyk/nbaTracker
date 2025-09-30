from django.db import models


class Team(models.Model):
    team_id = models.IntegerField(unique=True, primary_key=True)
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name
    
    class Meta:
        db_table = 'teams'


class Player(models.Model):
    player_id = models.IntegerField(unique=True, primary_key=True)
    name = models.CharField(max_length=100)
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='players')
    
    def __str__(self):
        return self.name
    
    class Meta:
        db_table = 'players'


class Game(models.Model):
    game_id = models.IntegerField(unique=True, primary_key=True)
    date = models.DateField()
    
    def __str__(self):
        return f"Game {self.game_id}"
    
    class Meta:
        db_table = 'games'


class Shot(models.Model):
    ACTION_TYPES = [
        ('pickAndRoll', 'Pick & Roll'),
        ('isolation', 'Isolation'),
        ('postUp', 'Post-up'),
        ('offBallScreen', 'Off-Ball Screen'),
    ]
    
    shot_id = models.IntegerField(unique=True, primary_key=True)
    player = models.ForeignKey(Player, on_delete=models.CASCADE, related_name='shots')
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='shots')
    points = models.IntegerField()
    shooting_foul_drawn = models.BooleanField(default=False)
    shot_loc_x = models.FloatField()
    shot_loc_y = models.FloatField()
    action_type = models.CharField(max_length=20, choices=ACTION_TYPES)
    
    def __str__(self):
        return f"{self.player.name} - {self.points} pts"
    
    class Meta:
        db_table = 'shots'


class Pass(models.Model):
    ACTION_TYPES = [
        ('pickAndRoll', 'Pick & Roll'),
        ('isolation', 'Isolation'),
        ('postUp', 'Post-up'),
        ('offBallScreen', 'Off-Ball Screen'),
    ]
    
    pass_id = models.IntegerField(unique=True, primary_key=True)
    player = models.ForeignKey(Player, on_delete=models.CASCADE, related_name='passes')
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='passes')
    completed_pass = models.BooleanField()
    potential_assist = models.BooleanField(default=False)
    turnover = models.BooleanField(default=False)
    ball_start_loc_x = models.FloatField()
    ball_start_loc_y = models.FloatField()
    ball_end_loc_x = models.FloatField()
    ball_end_loc_y = models.FloatField()
    action_type = models.CharField(max_length=20, choices=ACTION_TYPES)
    
    def __str__(self):
        return f"{self.player.name} pass"
    
    class Meta:
        db_table = 'passes'


class Turnover(models.Model):
    ACTION_TYPES = [
        ('pickAndRoll', 'Pick & Roll'),
        ('isolation', 'Isolation'),
        ('postUp', 'Post-up'),
        ('offBallScreen', 'Off-Ball Screen'),
    ]
    
    turnover_id = models.IntegerField(unique=True, primary_key=True)
    player = models.ForeignKey(Player, on_delete=models.CASCADE, related_name='turnovers')
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='turnovers')
    tov_loc_x = models.FloatField()
    tov_loc_y = models.FloatField()
    action_type = models.CharField(max_length=20, choices=ACTION_TYPES)
    
    def __str__(self):
        return f"{self.player.name} turnover"
    
    class Meta:
        db_table = 'turnovers'

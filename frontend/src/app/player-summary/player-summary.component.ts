import {
  ChangeDetectorRef,
  Component,
  OnDestroy,
  OnInit,
  ViewEncapsulation
} from '@angular/core';
import {ActivatedRoute} from '@angular/router';
import {untilDestroyed, UntilDestroy} from '@ngneat/until-destroy';
import {PlayersService} from '../_services/players.service';
import {PlayerSummary} from './player-summary.interface';

@UntilDestroy()
@Component({
  selector: 'player-summary-component',
  templateUrl: './player-summary.component.html',
  styleUrls: ['./player-summary.component.scss'],
  encapsulation: ViewEncapsulation.None,
})
export class PlayerSummaryComponent implements OnInit, OnDestroy {
  playerData: PlayerSummary | null = null;
  playerID: number = 0;
  loading = true;
  error: string | null = null;

  constructor(
    protected activatedRoute: ActivatedRoute,
    protected cdr: ChangeDetectorRef,
    protected playersService: PlayersService,
  ) {}

  ngOnInit(): void {
    this.activatedRoute.queryParams.subscribe(params => {
      this.playerID = params['playerID'] || 0;
      this.loadPlayerData();
    });
  }

  loadPlayerData(): void {
    this.loading = true;
    this.error = null;
    
    this.playersService.getPlayerSummary(this.playerID)
      .pipe(untilDestroyed(this))
      .subscribe({
        next: (response) => {
          this.playerData = response.apiResponse;
          this.loading = false;
          this.cdr.detectChanges();
        },
        error: (err) => {
          this.error = 'Failed to load player data';
          this.loading = false;
          console.error('Error loading player data:', err);
          this.cdr.detectChanges();
        }
      });
  }

  ngOnDestroy() {}
}
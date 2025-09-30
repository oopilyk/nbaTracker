export interface ShotLocation {
  loc: [number, number];
  points: number;
}

export interface PassLocation {
  startLoc: [number, number];
  endLoc: [number, number];
  isCompleted: boolean;
  isPotentialAssist: boolean;
  isTurnover: boolean;
}

export interface TurnoverLocation {
  loc: [number, number];
}

export interface ActionTypeStats {
  totalShotAttempts: number;
  totalPoints: number;
  totalPasses: number;
  totalPotentialAssists: number;
  totalTurnovers: number;
  totalPassingTurnovers: number;
  shots: ShotLocation[];
  passes: PassLocation[];
  turnovers: TurnoverLocation[];
}

export interface PlayerSummary {
  name: string;
  playerID: number;
  totalShotAttempts: number;
  totalPoints: number;
  totalPasses: number;
  totalPotentialAssists: number;
  totalTurnovers: number;
  totalPassingTurnovers: number;
  pickAndRollCount: number;
  isolationCount: number;
  postUpCount: number;
  offBallScreenCount: number;
  pickAndRoll: ActionTypeStats;
  isolation: ActionTypeStats;
  postUp: ActionTypeStats;
  offBallScreen: ActionTypeStats;
  // Rankings
  totalShotAttemptsRank: number;
  totalPointsRank: number;
  totalPassesRank: number;
  totalPotentialAssistsRank: number;
  totalTurnoversRank: number;
  totalPassingTurnoversRank: number;
  pickAndRollCountRank: number;
  isolationCountRank: number;
  postUpCountRank: number;
  offBallScreenCountRank: number;
}

export interface PlayerSummaryResponse {
  endpoint: string;
  apiResponse: PlayerSummary;
}

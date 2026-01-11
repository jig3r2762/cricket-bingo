export interface Player {
  name: string;
}

export interface GameState {
  session_id: string;
  player: Player;
  board: string[][];
  marked: boolean[][];
  remaining: number;
  wildcards_left: number;
  game_over: boolean;
  completed_lines?: string[];
  bingo_count?: number;
}

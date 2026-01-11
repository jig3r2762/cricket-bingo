import { Users, Trophy } from "lucide-react";

interface GameHeaderProps {
  playerName: string;
  remaining: number;
}

const GameHeader = ({ playerName, remaining }: GameHeaderProps) => {
  return (
    <div className="text-center space-y-6">
      {/* Main Title */}
      <div className="space-y-2">
        <div className="flex items-center justify-center gap-3">
          <span className="text-4xl animate-bounce-subtle">🏏</span>
          <h1 className="font-display text-5xl md:text-7xl tracking-wider text-gradient drop-shadow-lg">
            CRICKET BINGO
          </h1>
          <span className="text-4xl animate-bounce-subtle" style={{ animationDelay: '0.5s' }}>🏆</span>
        </div>
        <p className="text-muted-foreground text-lg font-medium tracking-wide uppercase">
          Hit the wicket, win the game!
        </p>
      </div>
      
      {/* Player Info Card */}
      <div className="relative">
        <div className="absolute inset-0 bg-primary/20 blur-xl rounded-3xl"></div>
        <div className="relative bg-card/80 backdrop-blur-sm border-2 border-primary/50 rounded-2xl p-6 glow-gold">
          <p className="text-sm text-muted-foreground uppercase tracking-widest mb-2">
            Now Playing
          </p>
          <div className="flex items-center justify-center gap-3">
            <div className="w-12 h-12 rounded-full bg-primary flex items-center justify-center">
              <Trophy className="w-6 h-6 text-primary-foreground" />
            </div>
            <span className="text-3xl md:text-4xl font-bold text-foreground">
              {playerName}
            </span>
          </div>
        </div>
      </div>
      
      {/* Remaining Players Badge */}
      <div className="inline-flex items-center gap-2 px-5 py-2.5 bg-secondary/20 border border-secondary/50 rounded-full">
        <Users className="w-5 h-5 text-secondary" />
        <span className="text-secondary font-semibold">
          {remaining} Players Remaining
        </span>
      </div>
    </div>
  );
};

export default GameHeader;
import { Button } from "@/components/ui/button";
import { Sparkles, SkipForward, Loader2, Zap } from "lucide-react";

interface GameControlsProps {
  wildcardsLeft: number;
  isLoading: boolean;
  onNext: () => void;
  onWildcard: () => void;
}

const GameControls = ({ wildcardsLeft, isLoading, onNext, onWildcard }: GameControlsProps) => {
  return (
    <div className="flex flex-col sm:flex-row gap-4 w-full max-w-md mx-auto">
      {/* Next Player Button */}
      <Button
        onClick={onNext}
        disabled={isLoading}
        size="lg"
        className="flex-1 h-16 text-lg font-bold bg-primary hover:bg-primary/90 text-primary-foreground border-2 border-primary shadow-lg hover:shadow-xl transition-all duration-300 hover:scale-[1.02] glow-gold"
      >
        {isLoading ? (
          <Loader2 className="w-6 h-6 mr-2 animate-spin" />
        ) : (
          <SkipForward className="w-6 h-6 mr-2" />
        )}
        Next Player
      </Button>
      
      {/* Wildcard Button */}
      <Button
        onClick={onWildcard}
        disabled={isLoading || wildcardsLeft === 0}
        size="lg"
        className="flex-1 h-16 text-lg font-bold bg-secondary hover:bg-secondary/90 text-secondary-foreground border-2 border-secondary/80 shadow-lg hover:shadow-xl transition-all duration-300 hover:scale-[1.02] disabled:opacity-40 disabled:cursor-not-allowed"
      >
        {isLoading ? (
          <Loader2 className="w-6 h-6 mr-2 animate-spin" />
        ) : (
          <Zap className="w-6 h-6 mr-2" />
        )}
        <span className="flex items-center gap-2">
          Wildcard
          <span className="inline-flex items-center justify-center w-7 h-7 rounded-full bg-secondary-foreground/20 text-sm">
            {wildcardsLeft}
          </span>
        </span>
      </Button>
    </div>
  );
};

export default GameControls;
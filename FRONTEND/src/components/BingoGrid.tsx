import { useEffect, useState } from "react";
import { cn } from "@/lib/utils";
import { getRuleIcon, shouldShowLabel } from "@/lib/ruleIcons";

interface BingoGridProps {
  board: string[][];
  marked: boolean[][];
  onCellClick: (row: number, col: number) => void;
  animationState?: { row: number; col: number; type: "correct" | "wrong" } | null;
}

const BingoGrid = ({ board, marked, onCellClick, animationState }: BingoGridProps) => {
  const [animatingCell, setAnimatingCell] = useState<{ row: number; col: number; type: "correct" | "wrong" } | null>(null);

  useEffect(() => {
    if (animationState) {
      setAnimatingCell(animationState);
      // Clear animation after 1 second
      const timer = setTimeout(() => {
        setAnimatingCell(null);
      }, 1000);
      return () => clearTimeout(timer);
    }
  }, [animationState]);

  return (
    <div className="relative">
      <div className="absolute inset-0 bg-bingo-marked/10 blur-3xl rounded-3xl" />

      <div className="relative bg-card/50 backdrop-blur-sm border-2 border-border rounded-2xl p-3 md:p-4">
        <div className="grid grid-cols-4 gap-2 md:gap-3 w-full max-w-md mx-auto">
          {board.map((row, rowIndex) =>
            row.map((cell, colIndex) => {
              const isMarked = marked[rowIndex]?.[colIndex];
              const isAnimating = animatingCell?.row === rowIndex && animatingCell?.col === colIndex;
              const animationType = animatingCell?.type;
              const iconPath = getRuleIcon(cell);
              const showLabel = shouldShowLabel(cell);

              return (
                <div
                  key={`${rowIndex}-${colIndex}`}
                  onClick={() => !isMarked && onCellClick(rowIndex, colIndex)}
                  className={cn(
                    "aspect-square flex flex-col items-center justify-center p-2 rounded-xl border-2 transition-all duration-300",
                    isMarked
                      ? "bg-bingo-marked border-bingo-marked-border text-bingo-marked-foreground shadow-lg glow-green cursor-not-allowed"
                      : "bg-bingo-unmarked border-bingo-unmarked-border text-bingo-unmarked-foreground hover:border-primary/50 hover:bg-muted/50 cursor-pointer",
                    // Animation classes
                    isAnimating && animationType === "correct" && "animate-pulse bg-green-500 border-green-600 shadow-lg shadow-green-500/50",
                    isAnimating && animationType === "wrong" && "animate-pulse bg-red-500 border-red-600 shadow-lg shadow-red-500/50"
                  )}
                >
                  {/* Icon */}
                  <div className="relative w-full h-[60%] flex items-center justify-center">
                    {isMarked && (
                      <span className="absolute top-0 right-0 text-green-500 text-lg z-10">✓</span>
                    )}
                    {isAnimating && animationType === "correct" && (
                      <span className="absolute top-0 right-0 text-white text-lg z-10">✅</span>
                    )}
                    {isAnimating && animationType === "wrong" && (
                      <span className="absolute top-0 right-0 text-white text-lg z-10">❌</span>
                    )}
                    <img
                      src={iconPath}
                      alt={cell}
                      className={cn(
                        "max-w-full max-h-full object-contain",
                        isMarked && "opacity-80",
                        isAnimating && animationType === "correct" && "brightness-110",
                        isAnimating && animationType === "wrong" && "opacity-50"
                      )}
                      onError={(e) => {
                        // Fallback to placeholder if icon fails to load
                        const target = e.target as HTMLImageElement;
                        target.src = "/placeholder.svg";
                      }}
                    />
                  </div>
                  
                  {/* Label text (optional, shown below icon) */}
                  {showLabel && (
                    <span className={cn(
                      "text-[10px] md:text-xs font-semibold leading-tight text-center line-clamp-2",
                      isMarked && "text-bingo-marked-foreground",
                      !isMarked && "text-bingo-unmarked-foreground",
                      isAnimating && "text-white"
                    )}>
                    {cell}
                  </span>
                  )}
                </div>
              );
            })
          )}
        </div>
      </div>
    </div>
  );
};

export default BingoGrid;

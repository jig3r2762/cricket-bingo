import { useEffect, useState } from "react";
import { useToast } from "@/hooks/use-toast";
import { gameService, getApiBaseUrl } from "@/services/gameService";
import { GameState } from "@/types/game";
import GameHeader from "@/components/GameHeader";
import BingoGrid from "@/components/BingoGrid";
import GameControls from "@/components/GameControls";
import { Loader2 } from "lucide-react";

const MOCK_GAME_STATE: GameState = {
  player: { name: "Virat Kohli" },
  board: [
    ["Six!", "Bowled", "LBW", "Catch"],
    ["Four", "No Ball", "Wide", "Run Out"],
    ["Maiden", "Dot Ball", "Single", "Double"],
    ["Wicket", "Boundary", "Hat-trick", "Century"],
  ],
  marked: [
    [true, false, false, true],
    [false, true, false, false],
    [false, false, true, false],
    [true, false, false, true],
  ],
  remaining: 8,
  wildcards_left: 2,
};

const Index = () => {
  const [gameState, setGameState] = useState<GameState | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [isInitializing, setIsInitializing] = useState(true);
  // const [useMock, setUseMock] = useState(false);
  const [animationState, setAnimationState] = useState<{ row: number; col: number; type: "correct" | "wrong" } | null>(null);
  const { toast } = useToast();

  useEffect(() => {
    const initGame = async () => {
      try {
        const state = await gameService.startGame();
        setGameState(state);
      } catch (error) {
        toast({
          title: "Backend not reachable",
          description: "Make sure FastAPI is running on port 8000",
          variant: "destructive",
        });
      } finally {
        setIsInitializing(false);
      }
    };
  
    initGame();
  }, []);
  

  const handleNext = async () => {
    setIsLoading(true);
    try {
      const state = await gameService.nextPlayer();
      setGameState(state);
    } catch (error) {
      toast({
        title: "Error",
        description: "Failed to move to next player",
        variant: "destructive",
      });
    } finally {
      setIsLoading(false);
    }
  };
  

  const handleWildcard = async () => {
    setIsLoading(true);
    try {
      const state = await gameService.useWildcard();
      setGameState(state);
      toast({
        title: "⚡ Wildcard used",
        description: "A cell has been marked",
      });
    } catch (error) {
      toast({
        title: "Error",
        description: "Failed to use wildcard",
        variant: "destructive",
      });
    } finally {
      setIsLoading(false);
    }
  };
  

  const handleCellClick = async (row: number, col: number) => {
    if (!gameState || isLoading) return;
    if (gameState.marked[row][col]) return;
  
    setIsLoading(true);
  
    try {
      const res = await gameService.guessCell(row, col);
  
      setAnimationState({
        row,
        col,
        type: res.correct ? "correct" : "wrong",
      });
  
      setGameState(res);
  
      toast({
        title: res.correct ? "✅ Correct!" : "❌ Wrong",
        description: res.correct
          ? "Cell marked. Next player's turn."
          : "Next player's turn.",
        variant: res.correct ? "default" : "destructive",
      });
    } catch (error) {
      toast({
        title: "Error",
        description: "Failed to process move",
        variant: "destructive",
      });
    } finally {
      setIsLoading(false);
    }
  };
  
  

  
  if (isInitializing) {
    return (
      <main className="min-h-screen flex items-center justify-center bg-stadium">
        <div className="text-center space-y-6">
          <div className="relative">
            <div className="absolute inset-0 bg-primary/30 blur-2xl rounded-full"></div>
            <Loader2 className="relative w-16 h-16 animate-spin text-primary mx-auto" />
          </div>
          <div className="space-y-2">
            <p className="font-display text-2xl text-gradient">Loading...</p>
            <p className="text-muted-foreground">Preparing the pitch</p>
          </div>
        </div>
      </main>
    );
  }

  if (!gameState) {
    const apiUrl = getApiBaseUrl();
    const currentUrl = typeof window !== "undefined" ? window.location.origin : "";
    
    return (
      <main className="min-h-screen flex items-center justify-center bg-stadium">
        <div className="text-center space-y-6 p-8">
          <span className="text-6xl">🏏</span>
          <h1 className="font-display text-4xl text-gradient">Cricket Bingo</h1>
          <p className="text-muted-foreground max-w-md">
            Unable to connect to game server. Make sure your backend is running.
          </p>
          <div className="space-y-2">
            <code className="block bg-muted/50 px-4 py-2 rounded-lg text-sm text-muted-foreground">
              Frontend: {currentUrl || "http://localhost:8080"}
            </code>
            <code className="block bg-muted/50 px-4 py-2 rounded-lg text-sm text-muted-foreground">
              Backend API: {apiUrl}
            </code>
          </div>
        </div>
      </main>
    );
  }

  return (
    <main className="min-h-screen bg-stadium py-8 px-4">
      {/* Decorative elements */}
      <div className="fixed inset-0 overflow-hidden pointer-events-none">
        <div className="absolute top-20 left-10 w-32 h-32 bg-primary/10 rounded-full blur-3xl"></div>
        <div className="absolute bottom-20 right-10 w-40 h-40 bg-secondary/10 rounded-full blur-3xl"></div>
        <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-96 h-96 bg-accent/5 rounded-full blur-3xl"></div>
      </div>
      
      <div className="relative max-w-lg mx-auto space-y-8">
        <GameHeader
          playerName={gameState.player.name}
          remaining={gameState.remaining}
        />
        
        <BingoGrid
          board={gameState.board}
          marked={gameState.marked}
          onCellClick={handleCellClick}
          animationState={animationState}
        />
        
        <GameControls
          wildcardsLeft={gameState.wildcards_left}
          isLoading={isLoading}
          onNext={handleNext}
          onWildcard={handleWildcard}
        />
        
        {/* Demo mode indicator */}
        { (
          <p className="text-center text-sm text-muted-foreground">
            🎮 Demo Mode — Click buttons to simulate gameplay
          </p>
        )}
      </div>
    </main>
  );
};

export default Index;
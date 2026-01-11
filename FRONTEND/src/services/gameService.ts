import { GameState } from "@/types/game";

// Auto-detect API URL based on current host
export const getApiBaseUrl = (): string => {
  // Check for environment variable first (production)
  if (import.meta.env.VITE_API_URL) {
    return import.meta.env.VITE_API_URL;
  }
  
  if (typeof window !== "undefined") {
    const hostname = window.location.hostname;
    // If accessing via network IP, use same IP for backend
    if (hostname !== "localhost" && hostname !== "127.0.0.1") {
      return `http://${hostname}:8000`;
    }
  }
  return "http://localhost:8000";
};

const getApiUrl = () => getApiBaseUrl();

// Session storage
let currentSessionId: string | null = null;

// Helper to get headers with session
const getHeaders = (includeContentType = false): HeadersInit => {
  const headers: HeadersInit = {};
  
  if (currentSessionId) {
    headers["X-Session-ID"] = currentSessionId;
  }
  
  if (includeContentType) {
    headers["Content-Type"] = "application/json";
  }
  
  return headers;
};

// Request timeout wrapper
const fetchWithTimeout = async (
  url: string,
  options: RequestInit = {},
  timeoutMs = 10000
): Promise<Response> => {
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), timeoutMs);
  
  try {
    const response = await fetch(url, {
      ...options,
      signal: controller.signal,
    });
    return response;
  } finally {
    clearTimeout(timeoutId);
  }
};

// Parse error response
const parseErrorResponse = async (response: Response): Promise<string> => {
  try {
    const data = await response.json();
    return data.detail || data.message || `HTTP ${response.status}`;
  } catch {
    return `HTTP ${response.status}: ${response.statusText}`;
  }
};

export const gameService = {
  // Get current session ID
  getSessionId(): string | null {
    return currentSessionId;
  },

  // Clear session (for starting new game)
  clearSession(): void {
    currentSessionId = null;
  },

  async startGame(): Promise<GameState> {
    const apiUrl = getApiUrl();
    
    // Clear any existing session when starting new game
    currentSessionId = null;
    
    const response = await fetchWithTimeout(`${apiUrl}/game/start`, {
      method: "POST",
    });
    
    if (!response.ok) {
      const errorMsg = await parseErrorResponse(response);
      throw new Error(`Failed to start game: ${errorMsg}`);
    }
    
    const data: GameState = await response.json();
    
    // Store the session ID for future requests
    if (data.session_id) {
      currentSessionId = data.session_id;
    }
    
    return data;
  },

  async nextPlayer(): Promise<GameState> {
    const apiUrl = getApiUrl();
    
    const response = await fetchWithTimeout(`${apiUrl}/game/next`, {
      method: "POST",
      headers: getHeaders(),
    });
    
    if (!response.ok) {
      const errorMsg = await parseErrorResponse(response);
      throw new Error(`Failed to get next player: ${errorMsg}`);
    }
    
    return response.json();
  },

  async useWildcard(): Promise<GameState> {
    const apiUrl = getApiUrl();
    
    const response = await fetchWithTimeout(`${apiUrl}/game/wildcard`, {
      method: "POST",
      headers: getHeaders(),
    });
    
    if (!response.ok) {
      const errorMsg = await parseErrorResponse(response);
      throw new Error(`Failed to use wildcard: ${errorMsg}`);
    }
    
    return response.json();
  },

  async getState(): Promise<GameState> {
    const apiUrl = getApiUrl();
    
    const response = await fetchWithTimeout(`${apiUrl}/game/state`, {
      headers: getHeaders(),
    });
    
    if (!response.ok) {
      const errorMsg = await parseErrorResponse(response);
      throw new Error(`Failed to get game state: ${errorMsg}`);
    }
    
    return response.json();
  },

  async guessCell(row: number, col: number): Promise<GameState & { correct: boolean }> {
    const apiUrl = getApiUrl();
    
    // Validate bounds
    if (row < 0 || row > 3 || col < 0 || col > 3) {
      throw new Error("Invalid cell position");
    }
    
    const response = await fetchWithTimeout(`${apiUrl}/game/guess`, {
      method: "POST",
      headers: getHeaders(true),
      body: JSON.stringify({ row, col }),
    });

    if (!response.ok) {
      const errorMsg = await parseErrorResponse(response);
      throw new Error(`Guess failed: ${errorMsg}`);
    }
    
    return response.json();
  },

  async endGame(): Promise<void> {
    if (!currentSessionId) return;
    
    const apiUrl = getApiUrl();
    
    try {
      await fetchWithTimeout(`${apiUrl}/game/end`, {
        method: "DELETE",
        headers: getHeaders(),
      });
    } finally {
      currentSessionId = null;
    }
  },
};

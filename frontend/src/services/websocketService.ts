// services/websocketService.ts
// Real-time WebSocket connection to the backend animation engine

export type MessageType =
  | "pipeline_start"
  | "metadata"
  | "step"
  | "complete"
  | "error";

export interface WSMessage {
  type: MessageType;
  [key: string]: unknown;
}

export interface ControlAction {
  action: "pause" | "resume" | "speed" | "seek";
  value?: number;
  step?: number;
}

type MessageHandler = (msg: WSMessage) => void;

export class AlgoWebSocket {
  private ws: WebSocket | null = null;
  private url: string;
  private onMessage: MessageHandler;

  constructor(
    url: string = "ws://localhost:8000/ws/visualize",
    onMessage: MessageHandler
  ) {
    this.url = url;
    this.onMessage = onMessage;
  }

  connect(): Promise<void> {
    return new Promise((resolve, reject) => {
      this.ws = new WebSocket(this.url);
      this.ws.onopen = () => resolve();
      this.ws.onerror = (e) => reject(e);
      this.ws.onmessage = (event) => {
        try {
          const data = JSON.parse(event.data) as WSMessage;
          this.onMessage(data);
        } catch (err) {
          console.error("Failed to parse WS message", err);
        }
      };
    });
  }

  send(data: object): void {
    if (this.ws?.readyState === WebSocket.OPEN) {
      this.ws.send(JSON.stringify(data));
    }
  }

  visualize(query: string, speed: number = 2): void {
    this.send({ query, speed });
  }

  control(action: ControlAction): void {
    this.send(action);
  }

  disconnect(): void {
    this.ws?.close();
    this.ws = null;
  }
}

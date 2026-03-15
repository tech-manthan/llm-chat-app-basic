type Role = "user" | "assistant";

export interface Message {
  role: Role;
  content: string;
}

export interface ChatReply {
  reply: string;
}

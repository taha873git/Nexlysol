export interface Account {
  id: string;
  name: string;
}

export interface Plan {
  id: string;
  name: string;
  price: number;
}

export interface ApiKey {
  id: string;
  key: string;
  accountId: string;
}

export interface UsageSummary {
  accountId: string;
  totalTokens: number;
}

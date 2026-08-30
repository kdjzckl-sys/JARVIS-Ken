export interface ViewCounts {
  /** Rows in the current view not yet logged on this device. */
  remaining: number;
  /** Rows in the current view that WERE logged on this device. */
  loggedInView: number;
  /** How many rows the current stage view holds. */
  viewTotal: number;
  /** Whether the search box is narrowing the list. */
  searching: boolean;
  /** How many rows survive the search. */
  shown: number;
  /** Sum of the cold stage chips, seeded from the queue fetch before first poll. */
  coldTotal: number;
}

export declare function viewCounts(a: {
  queue?: Array<{ id: string }>;
  filtered?: Array<{ id: string }>;
  done?: Record<string, string>;
  query?: string;
  stageRows?: Array<{ cold: boolean; count: number }>;
  totalEligible?: number;
}): ViewCounts;

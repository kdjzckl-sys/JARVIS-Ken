/**
 * Data layer for the FOMC engine (`os/career/fomc`).
 *
 * One loader, used by both the /fed page (server-rendered first paint) and
 * /api/fed (client polling). Shelling out to the Python CLI rather than porting
 * the ordered-logit model to TypeScript is deliberate: one implementation of the
 * reaction function, so the cockpit and the CLI can never disagree about what
 * the Fed is going to do.
 *
 * Class C — no model call, no spend. FRED_API_KEY stays inside the Python
 * process; nothing user-controlled reaches the shell (the engine takes no input,
 * it reads the next meeting off the scraped calendar).
 */
import fs from "node:fs/promises";
import path from "node:path";
import { getVaultPath } from "@/lib/vault";

export const FOMC_DIR = "os/career/fomc";

export interface Driver {
  feature: string;
  value: number | null;
  z: number;
  beta: number;
  contribution: number;
}

export interface Forecast {
  meeting: string;
  start?: string;
  sep: boolean;
  days_away: number;
  current_target_upper: number | null;
  probs: Record<string, number>;
  p_cut: number;
  p_hold: number;
  p_hike: number;
  expected_bp: number;
  implied_target_upper: number | null;
  drivers_tightening: Driver[];
  drivers_easing: Driver[];
  model: { trained: string; n_meetings: number; train_to: string };
}

export interface Score {
  n: number;
  from: string;
  to: string;
  accuracy_5class: number;
  accuracy_direction: number;
  mae_bp: number;
  log_loss: number;
  brier: number;
  baseline_always_hold: number;
  baseline_market_direction: number;
  baseline_persistence: number;
  n_moves: number;
  move_accuracy_direction: number;
  move_accuracy_5class: number;
  false_alarm_rate: number;
}

export interface CalibrationBin {
  bin: string;
  n: number;
  predicted: number | null;
  actual: number | null;
}

export interface Decision {
  date: string;
  delta_bp: number;
  label_name: string;
  target_before: number;
  target_after: number;
  scheduled: boolean;
}

export interface FedBundle {
  forecast: Forecast | null;
  score: Score | null;
  calibration: CalibrationBin[] | null;
  history: Decision[];
  ablation: { label: string; accuracy_direction: number; log_loss: number }[] | null;
  missing: string | null;
  asOf: string;
}

async function readJson<T>(repo: string, rel: string): Promise<T | null> {
  try {
    return JSON.parse(await fs.readFile(path.join(repo, rel), "utf8")) as T;
  } catch {
    // A missing artifact is a real state ("never built"), not an error the
    // caller has to handle — the UI renders the gap and names the command.
    return null;
  }
}

export async function getFed(): Promise<FedBundle> {
  const { execFile } = await import("child_process");
  const { promisify } = await import("util");
  const execFileAsync = promisify(execFile);
  const repo = getVaultPath();

  const [forecast, backtest, decisions, tuning] = await Promise.all([
    execFileAsync("python", [path.join(repo, FOMC_DIR, "cli.py"), "predict", "--json"], {
      cwd: path.join(repo, FOMC_DIR),
      timeout: 60_000,
      maxBuffer: 8 * 1024 * 1024,
    })
      .then((r) => {
        try {
          return JSON.parse(r.stdout) as Forecast;
        } catch {
          return null;
        }
      })
      .catch(() => null),
    readJson<Score & { preds?: unknown; calibration?: CalibrationBin[] }>(
      repo,
      `${FOMC_DIR}/models/backtest.json`,
    ),
    readJson<{ decisions: Decision[] }>(repo, `${FOMC_DIR}/data/decisions.json`),
    readJson<{ ablation?: { label: string; accuracy_direction: number; log_loss: number }[] }>(
      repo,
      `${FOMC_DIR}/models/tuning.json`,
    ),
  ]);

  // The backtest artifact carries every scored meeting. The dashboard needs the
  // headline metrics and the calibration table; shipping 230 prediction objects
  // on every poll is wasted bytes.
  let score: Score | null = null;
  let calibration: CalibrationBin[] | null = null;
  if (backtest) {
    const { preds: _preds, calibration: cal, ...rest } = backtest;
    score = rest as Score;
    calibration = cal ?? null;
  }

  return {
    forecast,
    score,
    calibration,
    history: (decisions?.decisions ?? []).slice(-24).reverse(),
    ablation: tuning?.ablation ?? null,
    missing: forecast
      ? null
      : "No trained model. Run `python cli.py all` in os/career/fomc.",
    asOf: new Date().toISOString(),
  };
}

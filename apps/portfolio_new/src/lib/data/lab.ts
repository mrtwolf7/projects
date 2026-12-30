export type LabProject = {
  title: string;
  slug: string;
  category: string;
  status: string;
  updated: string;
  description: string;
  focus: string;
  next: string[];
  progress: number;
};

export const labProjects: LabProject[] = [
  {
    title: "Understanding weather forecast accuracy",
    slug: "weather-forecast-accuracy",
    category: "Weather · Predictive modelling",
    status: "Active investigation",
    updated: "December 2026",
    description: "A longer-running investigation into how forecast accuracy changes with prediction horizon, using snapshots of forecasts alongside observed weather.",
    focus: "Understanding forecast errors at different prediction horizons and how the original forecast changes as an event gets closer.",
    next: [
      "Normalise and inspect the weather variables",
      "Create train/test splits by forecast event to avoid leakage",
      "Compare baseline approaches across forecast horizons"
    ],
    progress: 0
  }
];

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
    title: "BBC London weather",
    slug: "weather-forecast-accuracy",
    category: "Weather · Predictive modelling",
    status: "Project refining",
    updated: "December 2026",
    description: "When is the BBC weather the most accurate? I ran this analysis for London over summer 2026",
    focus: "Understanding forecast errors at different prediction horizons and how the original forecast changes as an event gets closer.",
    next: [
      "Import the project in vercel"
    ],
    progress: 0
  },
  {
    title: "F1 analysis",
    slug: "f1-analysis",
    category: "Sport · Data analysis",
    status: "Project migration",
    updated: "December 2026",
    description: "F1 analysis over predictability trends",
    focus: "An exploration of race outcomes and predictability over time, using historical Formula 1 data.",
    next: [
      "Import the project in vercel",
      "Build the predictive part?"
    ],
    progress: 0
  }
];

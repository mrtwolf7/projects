export type Project = {
  title: string;
  slug: string;
  description: string;
  summary: string;
  category: string;
  year: string;
  type: string;
  stack: string[];
  demoUrl?: string;
  repoUrl?: string;
  scriptUrl?: string;
  featured?: boolean;
  image?: string;
  accent: string;
  visual: string;
  question: string;
  approach: string[];
};

export const projects: Project[] = [
  {
    title: "F1 Analysis",
    slug: "f1-analysis",
    description: "What makes some Formula 1 races more predictable than others?",
    summary: "An exploration of race outcomes and predictability over time, using historical Formula 1 data.",
    category: "Sport · Data analysis",
    year: "2026",
    demoUrl: "https://f1-predictability.onrender.com",
    repoUrl: "https://github.com/mrtwolf7/projects/tree/main/f1_analysis",
    type: "Dash",
    stack: ["Dash", "Pandas"],
    featured: true,
    accent: "blue",
    visual: "01",
    question: "What are the most predictable F1 races, and has that changed over time?",
    approach: ["Explore historical race results", "Define and compare measures of predictability", "Look for changes across seasons"]
  },
  {
    title: "Weather data explorer",
    slug: "weather-data-explorer",
    description: "Does it always rain on Easter Monday in Rome? Is it worse than other Italian cities?",
    summary: "A city-by-city exploration of historical weather, seasonal patterns and the stories hidden in everyday climate data.",
    category: "Weather · Exploration",
    year: "2026",
    demoUrl: "https://weather-it78.onrender.com",
    repoUrl: "https://github.com/mrtwolf7/projects/tree/main/weather",
    type: "Dash",
    stack: ["Dash", "Pandas"],
    featured: true,
    accent: "green",
    visual: "02",
    question: "How unusual is the weather on a particular date, compared with the rest of the year?",
    approach: ["Collect and standardise historical observations", "Compare cities and calendar dates", "Present patterns through interactive charts"]
  },
  {
    title: "Cities & daylight",
    slug: "cities-daylight",
    description: "Comparing sunrise and sunset times across cities.",
    summary: "A small interactive comparison of daylight rhythms and how they change across places and seasons.",
    category: "Cities · Visualisation",
    year: "2026",
    demoUrl: "https://daylights-of38.onrender.com",
    repoUrl: "https://github.com/mrtwolf7/projects/tree/main/sunrise",
    type: "Dash",
    stack: ["Dash", "Pandas"],
    accent: "orange",
    visual: "03",
    question: "How different are the daylight patterns of cities at similar latitudes?",
    approach: ["Compare sunrise and sunset times", "Explore seasonal variation", "Make differences between cities easy to see"]
  },
  {
    title: "Tennis predictability",
    slug: "tennis-predictability",
    description: "Tennis nowadays can feel predictable. How true is that?",
    summary: "An interactive look at patterns in tennis, with a focus on whether players and outcomes are as predictable as they seem.",
    category: "Sport · Data exploration",
    year: "2026",
    demoUrl: "https://tennis-predictability.vercel.app/",
    repoUrl: "https://github.com/mrtwolf7/projects/tree/main/tennis",
    type: "Svelte",
    stack: ["Svelte", "D3", "Pandas"],
    featured: true,
    accent: "purple",
    visual: "04",
    question: "How much can match outcomes and player behaviour be anticipated?",
    approach: ["Explore player and match-level patterns", "Compare predictability across situations", "Build interactive views of the data"]
  },
  {
    title: "Serve like McEnroe",
    slug: "serve-like-mcenroe",
    description: "McEnroe was known for his lethal second serve. Who could be his heir?",
    summary: "A tennis-focused investigation into second serves and the players who make them count.",
    category: "Sport · Tennis",
    year: "2026",
    demoUrl: "https://mcenroe.vercel.app/",
    repoUrl: "https://github.com/mrtwolf7/projects/tree/main/tennis/mcenroe",
    type: "Svelte",
    stack: ["Svelte", "D3", "Pandas"],
    accent: "red",
    visual: "05",
    image: "/images/mcenroe.jpeg",
    question: "Which players have the most distinctive or effective second serves?",
    approach: ["Compare second-serve performance", "Explore player-level differences", "Identify interesting historical comparisons"]
  },
  {
    title: "Movie success prediction",
    slug: "movie-success-prediction",
    description: "Can we predict whether a film will be a box-office success?",
    summary: "A notebook-based analysis exploring the relationship between movie budgets and box-office performance.",
    category: "Film · Modelling",
    year: "2026",
    scriptUrl: "https://github.com/mrtwolf7/projects/blob/main/movies_budgets/movies_analysis.ipynb",
    repoUrl: "https://github.com/mrtwolf7/projects/tree/main/movies_budgets",
    type: "Jupyter",
    stack: ["Jupyter", "Pandas", "scikit-learn"],
    accent: "gold",
    visual: "06",
    question: "How much can a film's commercial success be anticipated from information available before release?",
    approach: ["Explore budgets and box-office outcomes", "Investigate useful explanatory variables", "Evaluate the limits of prediction"]
  },
  {
    title: "Music instruments identifier",
    slug: "music-instruments-identifier",
    description: "A small interface that identifies instruments in a music track.",
    summary: "An experiment combining an audio classification model with an interface for exploring its predictions.",
    category: "Music · Experiment",
    year: "2026",
    repoUrl: "https://github.com/mrtwolf7/projects/tree/main/music_track",
    type: "Streamlit",
    stack: ["Streamlit", "CNN", "Keras"],
    accent: "pink",
    visual: "07",
    question: "Can a model identify the instruments present in a piece of music?",
    approach: ["Prepare audio inputs", "Explore model predictions", "Expose the results through a simple interface"]
  }
];

export const featuredProjects = projects.filter((project) => project.featured);
export const getProject = (slug: string) => projects.find((project) => project.slug === slug);

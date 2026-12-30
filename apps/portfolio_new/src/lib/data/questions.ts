export type Question = {
  title: string;
  category: string;
  note: string;
  status: string;
};

export const questions: Question[] = [
  {
    title: "The pop corn project",
    category: "Food · Time",
    note: "What is the right combination of time and temperature to get the most pop corns popped and the least burnt",
    status: "To explore"
  },
  {
    title: "Words of love",
    category: "Music",
    note: "How have the Beatles lyrics changed over time",
    status: "To explore"
  },
  {
    title: "Can AI predict (movie) taste",
    category: "Movies",
    note: "How much context does AI need to correctly predict (and within what margin) the score of a new movie on Rotten Tomatoes for instance",
    status: "To explore"
  },
    {
    title: "Can AI clock movie references",
    category: "Movies",
    note: "Is AI good at catching visual references in movies? Idea is to start with couple of episodes from The Simpsons",
    status: "To explore"
  },  
];

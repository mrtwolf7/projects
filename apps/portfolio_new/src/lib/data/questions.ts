export type Question = {
  title: string;
  category: string;
  note: string;
  status: string;
};

export const questions: Question[] = [
  {
    title: "How predictable is a tennis player's second serve?",
    category: "Sport · Tennis",
    note: "Could serve placement, speed and match context reveal patterns that are difficult to spot by watching alone?",
    status: "To explore"
  },
  {
    title: "How much does a transport network shape a city's accessibility?",
    category: "Cities · Mobility",
    note: "What changes when accessibility is measured by the journeys people can actually make, rather than distance alone?",
    status: "To explore"
  },
  {
    title: "When should we trust a weather forecast?",
    category: "Weather · Data quality",
    note: "Can forecast confidence be better understood by looking at horizon, location and weather conditions together?",
    status: "Connected to the lab"
  },
  {
    title: "What makes a film commercially successful?",
    category: "Film · Economics",
    note: "How much can budget, genre, release timing and other available information tell us about box-office outcomes?",
    status: "To explore"
  }
];

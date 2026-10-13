import type { CdReelProps } from "./CdReel";

const FOOTER = "Concept stage. No customers yet. Not legal advice.";
const CRA = "EU Cyber Resilience Act, Art. 14. Reporting applies from 11 Sept 2026.";

export const CD_CLOCK: CdReelProps = {
  wordmark: "WARRANT",
  footer: FOOTER,
  scenes: [
    { kind: "text", seconds: 3.4, tag: "11 SEPT 2026", big: "The EU started a 24-hour clock.", sub: "For makers of software products." },
    {
      kind: "timeline",
      seconds: 13,
      source: CRA,
      stops: [
        { label: "24 hours", text: "Early warning, from when you learn a vulnerability is actively exploited." },
        { label: "72 hours", text: "Full notification." },
        { label: "14 days", text: "Final report, counted from when a fix or mitigation is available." },
      ],
    },
    { kind: "text", seconds: 4.4, big: "Has your team ever run this drill?", sub: "Tell me in the comments." },
    { kind: "text", seconds: 4.2, tag: "WARRANT", big: "Building the fast, provable middle.", sub: "In public. Follow along." },
  ],
};

export const CD_NOAPI: CdReelProps = {
  wordmark: "WARRANT",
  footer: FOOTER,
  scenes: [
    { kind: "text", seconds: 3.4, big: "You can't automate a report to the EU.", sub: "There is no API." },
    {
      kind: "stat",
      seconds: 5.6,
      value: "0 APIs",
      label: "ENISA's reporting platform takes human entries only.",
      source: "ENISA, Single Reporting Platform FAQ. EU Login + multi-factor sign-in.",
    },
    {
      kind: "text",
      seconds: 4.6,
      big: "1 primary + up to 20 secondary reps.",
      sub: "Named people file every report. Not software.",
    },
    {
      kind: "stat",
      seconds: 5.6,
      value: "43 days",
      label: "Median time to fix a known-exploited vulnerability. Up from 32.",
      source: "Verizon DBIR 2026, as reported by Dark Reading.",
    },
    { kind: "text", seconds: 4.6, big: "Warning clock: 24 hours. Median fix: 43 days.", sub: "That gap is the work." },
  ],
};

export const CD_EARLYWARNING: CdReelProps = {
  wordmark: "WARRANT",
  footer: "Concept stage. Design intent, not a service. Not legal advice.",
  scenes: [
    { kind: "text", seconds: 3.6, big: "What does a 24-hour warning actually need?", sub: "Four things, inside the clock." },
    { kind: "text", seconds: 4.2, tag: "1  TRIAGE", big: "Is it exploited, and is it in your build?", sub: "AI drafts the call. A person confirms." },
    { kind: "text", seconds: 4.0, tag: "2  WARN", big: "A drafted early warning, ready to review.", sub: "Your named representative files it." },
    { kind: "text", seconds: 4.0, tag: "3  FIX", big: "A fix built and tested on your product.", sub: "With a regression check." },
    { kind: "text", seconds: 4.2, tag: "4  PROVE", big: "A report pack with proof it's closed.", sub: "Ready for your representative to file." },
    { kind: "text", seconds: 4.4, big: "WARRANT never files for you.", sub: "You stay in control. Concept stage, no customers yet." },
  ],
};

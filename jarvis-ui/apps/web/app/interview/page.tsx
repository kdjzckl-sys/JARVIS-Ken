import { InterviewDesk } from "@/components/interview/InterviewDesk";

export const dynamic = "force-dynamic";

/**
 * /interview: Belfort's S&T Interview Desk. Sales & Trading prep: learn a topic, quiz on real reported
 * questions (graded reps land on the shared /learn deck), then a mock superday. Separate from the
 * /markets terminal. The page is a thin shell; everything streams from /api/interview/prep.
 */
export default function InterviewPage() {
  return <InterviewDesk />;
}

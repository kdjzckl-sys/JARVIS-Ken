import { InterviewDesk } from "@/components/interview/InterviewDesk";

export const dynamic = "force-dynamic";

/**
 * /interview — Jordan Belfort's Interview Desk. A standalone IB interview-prep
 * dashboard (separate from the /markets terminal). All state is client-side and
 * streams from /api/interview/prep, so the page is a thin shell over the desk.
 */
export default function InterviewPage() {
  return <InterviewDesk />;
}

"use client";

import { useState } from "react";
import { BriefView } from "@/components/BriefView";
import { Chat } from "@/components/Chat";
import { Steps } from "@/components/Steps";
import { getReport, type Report, type Step } from "@/lib/api";

const COMPANIES = ["Zerodha", "Razorpay", "Swiggy", "Postman", "Stripe", "Notion"]; // one click starts the research

export default function Page() {
  const [company, setCompany] = useState("");
  const [steps, setSteps] = useState<Step[]>([]);
  const [report, setReport] = useState<Report | null>(null);
  const [error, setError] = useState("");
  const [running, setRunning] = useState(false);

  async function research(name: string) {
    if (!name.trim() || running) return;
    setCompany(name);
    setSteps([]);
    setReport(null);
    setError("");
    setRunning(true);
    try {
      setReport(await getReport(name.trim(), (step) => setSteps((before) => [...before, step])));
    } catch (problem) {
      setError((problem as Error).message);
    } finally {
      setRunning(false);
    }
  }

  const used = running || steps.length > 0 || error !== "";
  const { brief } = report ?? {};
  const found = brief && [brief.what_they_do, brief.products, brief.tech_stack, brief.recent_news].some((facts) => facts.length);

  return (
    <main data-used={used}>
      <h1>Company Researcher</h1>
      <form className="ask" onSubmit={(event) => { event.preventDefault(); research(company); }}>
        <p>
          Tell me about{" "}
          <input
            aria-label="Company"
            placeholder="a company"
            required
            maxLength={100}
            autoComplete="off"
            value={company}
            onChange={(event) => setCompany(event.target.value)}
          />
        </p>
        <button disabled={running}>{running ? "Researching…" : "Research"}</button>
      </form>
      {!running && !found && (
        <div className="try">
          <p>Or try one of these:</p>
          {COMPANIES.map((name) => <button key={name} type="button" onClick={() => research(name)}>{name}</button>)}
        </div>
      )}
      {!used && (
        <p className="promise">
          In a minute or two you get what they do, their products, tech stack and recent news, with a source for every
          fact. Then you can ask questions.
        </p>
      )}

      {(running || steps.length > 0) && <Steps steps={steps} state={running ? "running" : error ? "failed" : "done"} />}
      {error && <p className="error" role="alert">{error}</p>}

      {report && (
        <div className="result" key={report.chat_id}>
          <BriefView report={report} />
          {found && <Chat chatId={report.chat_id} company={report.brief.name || report.company} />}
        </div>
      )}
    </main>
  );
}

"use client";

import { useState } from "react";
import { BriefView } from "@/components/BriefView";
import { Chat } from "@/components/Chat";
import { Questions } from "@/components/Questions";
import { Steps } from "@/components/Steps";
import { getKit, type Kit, type Step } from "@/lib/api";

export default function Page() {
  const [steps, setSteps] = useState<Step[]>([]);
  const [kit, setKit] = useState<Kit | null>(null);
  const [error, setError] = useState("");
  const [running, setRunning] = useState(false);

  async function research(form: FormData) {
    const company = String(form.get("company")).trim();
    const role = String(form.get("role")).trim();
    if (!company || !role || running) return;
    setSteps([]);
    setKit(null);
    setError("");
    setRunning(true);
    try {
      setKit(await getKit(company, role, (step) => setSteps((before) => [...before, step])));
    } catch (problem) {
      setError((problem as Error).message);
    } finally {
      setRunning(false);
    }
  }

  return (
    <main>
      <h1>Company Researcher</h1>
      <form
        className="ask"
        onSubmit={(event) => {
          event.preventDefault();
          research(new FormData(event.currentTarget));
        }}
      >
        <p>
          I have an interview at{" "}
          <input name="company" aria-label="Company" placeholder="company" required maxLength={100} autoComplete="off" />{" "}
          for the role of{" "}
          <input name="role" aria-label="Role" placeholder="role" required maxLength={100} autoComplete="off" />
        </p>
        <button disabled={running}>{running ? "Researching…" : "Research"}</button>
      </form>

      {(running || steps.length > 0) && <Steps steps={steps} state={running ? "running" : error ? "failed" : "done"} />}
      {error && <p className="error" role="alert">{error}</p>}

      {kit && (
        <div className="result">
          <div>
            <BriefView kit={kit} />
            {kit.questions && <Questions questions={kit.questions} />}
          </div>
          {/* No questions means that nothing was found, so there is nothing to talk about */}
          {kit.questions && <Chat key={kit.chat_id} chatId={kit.chat_id} company={kit.brief.name || kit.company} />}
        </div>
      )}
    </main>
  );
}

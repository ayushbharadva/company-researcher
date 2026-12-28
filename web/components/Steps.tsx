import type { Step } from "@/lib/api";

type Props = { steps: Step[]; state: "running" | "done" | "failed" };

/** What the AI is doing now. The list grows while the server works, and folds up when it is done. */
export function Steps({ steps, state }: Props) {
  const searches = steps.filter((step) => step.type === "tool").length;
  const title = {
    running: "Working. This can take a minute or two.",
    done: searches ? `Done in ${steps.length} steps, with ${searches} searches and pages` : "Done, with the research from last time",
    failed: "Stopped",
  }[state];

  return (
    // The key makes a new element when the state changes, so it is open while working and closed after
    <details className="steps" key={state} open={state !== "done"}>
      <summary>{title}</summary>
      <ol aria-live="polite">
        {steps.map((step, index) => (
          <li key={index} className={step.type} data-now={state === "running" && index === steps.length - 1}>
            <span>{step.text} {step.type === "tool" && <b>{step.detail}</b>}</span>
          </li>
        ))}
      </ol>
    </details>
  );
}

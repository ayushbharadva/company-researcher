import type { Kit } from "@/lib/api";

export function Questions({ questions }: { questions: NonNullable<Kit["questions"]> }) {
  return (
    <div className="questions">
      <section className="card">
        <h2>They may ask you</h2>
        <ol>{questions.they_may_ask.map((question) => <li key={question}>{question}</li>)}</ol>
      </section>
      <section className="card">
        <h2>You can ask them</h2>
        <ol>{questions.you_can_ask.map((question) => <li key={question}>{question}</li>)}</ol>
      </section>
    </div>
  );
}

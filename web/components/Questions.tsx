import type { Kit } from "@/lib/api";

/** Two kinds of questions, each with its own marker colour. */
export function Questions({ questions }: { questions: NonNullable<Kit["questions"]> }) {
  return (
    <>
      <section className="part">
        <h3><mark className="pink">They may ask you</mark></h3>
        <ul>{questions.they_may_ask.map((question) => <li key={question}>{question}</li>)}</ul>
      </section>
      <section className="part">
        <h3><mark className="green">You can ask them</mark></h3>
        <ul>{questions.you_can_ask.map((question) => <li key={question}>{question}</li>)}</ul>
      </section>
    </>
  );
}

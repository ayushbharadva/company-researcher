import type { Fact, Kit } from "@/lib/api";
import { SourceLink } from "./SourceLink";

function Facts({ title, facts }: { title: string; facts: Fact[] }) {
  return (
    <section>
      <h3>{title}</h3>
      {facts.length === 0 ? (
        <p className="dim">Not found</p>
      ) : (
        <ul>
          {facts.map((fact, index) => (
            <li key={index}>
              {fact.text} <SourceLink url={fact.source} />
            </li>
          ))}
        </ul>
      )}
    </section>
  );
}

export function BriefView({ kit }: { kit: Kit }) {
  const { brief, removed, company } = kit;
  const nothing = [brief.what_they_do, brief.products, brief.tech_stack, brief.recent_news].every((list) => !list.length);

  if (nothing)
    return (
      <section className="card">
        <h2>Nothing found about {company}</h2>
        <p>Check the spelling, or add the city or the website to the name.</p>
      </section>
    );

  return (
    <article className="card brief">
      <h2>{brief.name}</h2>
      <Facts title="What they do" facts={brief.what_they_do} />
      <Facts title="Products" facts={brief.products} />
      <Facts title="Tech stack" facts={brief.tech_stack} />
      <Facts title="Recent news" facts={brief.recent_news} />
      {removed > 0 && (
        <p className="dim">
          {removed === 1 ? "1 fact was" : `${removed} facts were`} left out, because the AI never saw the page it named.
        </p>
      )}
    </article>
  );
}

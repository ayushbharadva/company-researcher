"use client";

import { useState } from "react";
import type { Report } from "@/lib/api";
import { siteOf, SourceLink } from "./SourceLink";

const plural = (count: number, word: string) => `${count} ${word}${count === 1 ? "" : "s"}`;

export function BriefView({ report }: { report: Report }) {
  const { brief, removed, company } = report;
  const [marked, setMarked] = useState(""); // the site whose facts are highlighted now

  const parts = [
    { title: "What they do", facts: brief.what_they_do },
    { title: "Products", facts: brief.products },
    { title: "Tech stack", facts: brief.tech_stack },
    { title: "Recent news", facts: brief.recent_news },
  ];
  const all = parts.flatMap((part) => part.facts);

  if (!all.length)
    return (
      <section className="nothing">
        <h2>{removed ? `No facts with a source about ${company}` : `Nothing found about ${company}`}</h2>
        <p>
          {removed
            ? "The AI found something, but did not say on which page. Please try again."
            : "Check the spelling, or add the city or the website to the name."}
        </p>
      </section>
    );

  const sites = new Map<string, number>(); // site → how many facts come from it
  for (const fact of all) sites.set(siteOf(fact.source), (sites.get(siteOf(fact.source)) ?? 0) + 1);

  return (
    <article>
      <h2>{brief.name}</h2>
      <p className="origin">
        {plural(all.length, "fact")} from {plural(sites.size, "site")}. Choose a site to mark what it says.
      </p>
      <div className="sites" role="group" aria-label="Mark the facts of one site">
        {[...sites].sort((a, b) => b[1] - a[1]).map(([site, count]) => (
          <button key={site} type="button" aria-pressed={marked === site} onClick={() => setMarked(marked === site ? "" : site)}>
            {site} <span>{count}</span>
          </button>
        ))}
      </div>

      {parts.map(({ title, facts }) => (
        <section key={title} className="part">
          <h3>{title}</h3>
          {facts.length === 0 ? (
            <p className="dim">Not found</p>
          ) : (
            <ul>
              {facts.map((fact, index) => (
                <li key={index} className="fact">
                  <span>{marked === siteOf(fact.source) ? <mark>{fact.text}</mark> : fact.text}</span>
                  <SourceLink url={fact.source} />
                </li>
              ))}
            </ul>
          )}
        </section>
      ))}
      {removed > 0 && (
        <p className="dim removed">
          {removed === 1 ? "1 fact was" : `${removed} facts were`} left out, because the AI never saw the page it named.
        </p>
      )}
    </article>
  );
}

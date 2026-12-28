"use client";

import { Fragment, useEffect, useRef, useState } from "react";
import Markdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { askQuestion, type Step } from "@/lib/api";
import { siteOf } from "./SourceLink";

type Message = { from: "you" | "ai" | "error"; text: string };

const IDEAS = ["Who are their competitors?", "What should I read before the interview?"];

/** The answer is Markdown: bold text, lists and tables. Pictures are blocked, because a web page could sneak one in. */
function Answer({ text }: { text: string }) {
  const clean = text.replace(/【\((.*?)\)】/g, " ($1)").replace(/【(.*?)】/g, " ($1)"); // this model writes its sources in these brackets
  return (
    <Markdown
      remarkPlugins={[remarkGfm]}
      disallowedElements={["img"]}
      components={{
        // A long link shows only its site, like in the brief
        a: ({ href = "", children }) => (
          <a href={href} title={href} target="_blank" rel="noreferrer">{String(children).startsWith("http") ? siteOf(href) : children}</a>
        ),
        table: ({ children }) => <div className="table"><table>{children}</table></div>,
      }}
    >
      {clean}
    </Markdown>
  );
}

export function Chat({ chatId, company }: { chatId: string; company: string }) {
  const [messages, setMessages] = useState<Message[]>([]);
  const [question, setQuestion] = useState("");
  const [step, setStep] = useState<Step | null>(null); // what the AI does now
  const [busy, setBusy] = useState(false);
  const last = useRef<HTMLParagraphElement>(null); // your newest question

  // Go to the question, not to the end, so you read the answer from its beginning
  useEffect(() => {
    last.current?.scrollIntoView(); // the braces matter: new browsers return a promise here, and React can't use it
  }, [messages]);

  async function ask(text: string) {
    if (!text.trim() || busy) return;
    const add = (message: Message) => setMessages((before) => [...before, message]);
    add({ from: "you", text });
    setQuestion("");
    setBusy(true);
    try {
      add({ from: "ai", text: await askQuestion(chatId, text, setStep) });
    } catch (problem) {
      add({ from: "error", text: (problem as Error).message });
    } finally {
      setBusy(false);
      setStep(null);
    }
  }

  const newest = messages.findLastIndex((message) => message.from === "you");

  return (
    <>
      {/* Questions and answers become a part of the brief */}
      <section className="part talk" aria-live="polite">
        {messages.length === 0 && (
          <>
            <h3>Ask about {company}</h3>
            <div className="ideas">
              {IDEAS.map((idea) => <button key={idea} type="button" onClick={() => ask(idea)}>{idea}</button>)}
            </div>
          </>
        )}
        {messages.map((message, index) => {
          if (message.from === "ai") return <div key={index} className="answer"><Answer text={message.text} /></div>;
          if (message.from === "error") return <p key={index} className="error">{message.text}</p>;
          return (
            <Fragment key={index}>
              <h3>You asked</h3>
              <p className="you" ref={index === newest ? last : null}><mark>{message.text}</mark></p>
            </Fragment>
          );
        })}
        {busy && <p className="working"><span>{step?.type === "tool" ? `${step.text} ${step.detail}` : "Thinking"}</span></p>}
      </section>

      <form className="composer" onSubmit={(event) => { event.preventDefault(); ask(question); }}>
        <input
          aria-label={`Ask about ${company}`}
          placeholder={`Ask about ${company}`}
          value={question}
          maxLength={500}
          onChange={(event) => setQuestion(event.target.value)}
        />
        <button disabled={busy || !question.trim()}>Ask</button>
      </form>
    </>
  );
}

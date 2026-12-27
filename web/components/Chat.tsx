"use client";

import { useEffect, useRef, useState } from "react";
import Markdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { askQuestion, type Step } from "@/lib/api";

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
        a: ({ href, children }) => <a href={href} target="_blank" rel="noreferrer">{children}</a>,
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
  const list = useRef<HTMLDivElement>(null);

  useEffect(() => {
    list.current?.scrollTo({ top: list.current.scrollHeight });
  }, [messages, step]);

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

  return (
    <section className="card chat">
      <h2>Ask about {company}</h2>
      <div className="messages" ref={list} aria-live="polite">
        {messages.map((message, index) => (
          <div key={index} className={message.from}>
            {message.from === "ai" ? <Answer text={message.text} /> : message.text}
          </div>
        ))}
        {busy && <p className="dim now">{step?.type === "tool" ? `${step.text} ${step.detail}` : "Thinking"}</p>}
      </div>
      {messages.length === 0 && (
        <div className="ideas">
          {IDEAS.map((idea) => <button key={idea} type="button" onClick={() => ask(idea)}>{idea}</button>)}
        </div>
      )}
      <form onSubmit={(event) => { event.preventDefault(); ask(question); }}>
        <input
          aria-label="Your question"
          placeholder="Your question"
          value={question}
          maxLength={500}
          onChange={(event) => setQuestion(event.target.value)}
        />
        <button disabled={busy || !question.trim()}>Ask</button>
      </form>
    </section>
  );
}

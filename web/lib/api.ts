// Every call to our Python API, and the shapes it sends back (see app/api.py).

export type Fact = { text: string; source: string };

export type Brief = {
  name: string;
  what_they_do: Fact[];
  products: Fact[];
  tech_stack: Fact[];
  recent_news: Fact[];
};

export type Kit = {
  company: string;
  role: string;
  brief: Brief;
  questions: { they_may_ask: string[]; you_can_ask: string[] } | null; // empty when no facts were found
  removed: number; // facts left out, because the agent never saw their link
  chat_id: string;
};

export type Step = { type: "stage"; text: string } | { type: "tool"; text: string; detail: string };

type Line =
  | Step
  | ({ type: "kit" } & Kit)
  | { type: "answer"; text: string }
  | { type: "error"; text: string };

/** Send a request, and give back each line of the answer as soon as it arrives. */
async function* readLines(path: string, body: object): AsyncGenerator<Line> {
  const response = await fetch(`/api${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!response.ok || !response.body) throw new Error("The server did not answer. Is the Python API running?");

  const reader = response.body.pipeThrough(new TextDecoderStream()).getReader();
  let rest = ""; // a piece can stop in the middle of a line, so we keep the unfinished part
  while (true) {
    const { done, value } = await reader.read();
    if (done) return;
    const lines = (rest + value).split("\n");
    rest = lines.pop() ?? "";
    for (const line of lines) if (line) yield JSON.parse(line);
  }
}

/** Run one request. Calls onStep for every live step, and returns the last line: the result. */
async function run(path: string, body: object, onStep: (step: Step) => void) {
  for await (const line of readLines(path, body)) {
    if (line.type === "error") throw new Error(line.text);
    if (line.type === "stage" || line.type === "tool") onStep(line);
    else return line;
  }
  throw new Error("The connection stopped before the result arrived. Please try again.");
}

export async function getKit(company: string, role: string, onStep: (step: Step) => void) {
  return (await run("/kit", { company, role }, onStep)) as Kit;
}

export async function askQuestion(chatId: string, question: string, onStep: (step: Step) => void) {
  const line = await run("/chat", { chat_id: chatId, question }, onStep);
  return (line as { text: string }).text;
}

/** A small link that shows only the website's name. */
export function SourceLink({ url }: { url: string }) {
  const full = /^https?:\/\//.test(url) ? url : `https://${url}`;
  const site = full.replace(/^https?:\/\/(www\.)?/, "").split("/")[0];
  return (
    <a className="source" href={full} target="_blank" rel="noreferrer" title={full} aria-label={`Source: ${site}`}>
      {site}
    </a>
  );
}

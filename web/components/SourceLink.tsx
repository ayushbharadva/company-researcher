const withHttp = (url: string) => (/^https?:\/\//.test(url) ? url : `https://${url}`);

/** Only the website's name: https://www.zerodha.com/about becomes zerodha.com */
export const siteOf = (url: string) => withHttp(url).replace(/^https?:\/\/(www\.)?/, "").split("/")[0];

/** A small link that shows only the website's name. */
export function SourceLink({ url }: { url: string }) {
  const full = withHttp(url);
  return (
    <a className="source" href={full} target="_blank" rel="noreferrer" title={full} aria-label={`Source: ${siteOf(url)}`}>
      {siteOf(url)}
    </a>
  );
}

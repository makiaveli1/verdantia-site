type JsonLdProps = {
  data: Record<string, unknown>;
};

function stableJsonLdId(json: string) {
  let hash = 0;

  for (let index = 0; index < json.length; index += 1) {
    hash = (hash * 31 + json.charCodeAt(index)) | 0;
  }

  return `verdantia-json-ld-${Math.abs(hash)}`;
}

export function JsonLd({ data }: JsonLdProps) {
  // Safe: schema data is built from local TypeScript objects; escaping '<' prevents script-breakout payloads.
  const json = JSON.stringify(data).replace(/</g, "\\u003c");

  return (
    <script
      id={stableJsonLdId(json)}
      type="application/ld+json"
      dangerouslySetInnerHTML={{
        __html: json,
      }}
    />
  );
}

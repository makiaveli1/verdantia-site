import { ButtonLink } from "@/components/ButtonLink";

export default function NotFound() {
  return (
    <main id="main" className="inner-page not-found-page">
      <section className="section final-cta compact-cta" aria-labelledby="not-found-heading">
        <div className="shell final-cta-inner">
          <p className="section-kicker">Page not found</p>
          <h1 id="not-found-heading">This route has gone off the map.</h1>
          <p>
            The page may have moved, or the offer link may be out of date. Use the current offer ladder or return to the homepage.
          </p>
          <div className="page-hero-actions">
            <ButtonLink href="/offers" variant="light">
              Compare current offers
            </ButtonLink>
            <ButtonLink href="/" variant="secondary">
              Return home
            </ButtonLink>
          </div>
        </div>
      </section>
    </main>
  );
}
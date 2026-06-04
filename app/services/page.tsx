import Link from "next/link";
import { ButtonLink } from "@/components/ButtonLink";
import { EditorialImage } from "@/components/EditorialImage";
import { JsonLd } from "@/components/JsonLd";
import { PageHero } from "@/components/PageHero";
import { offers } from "@/lib/site";
import { pageMetadata } from "@/lib/metadata";
import { breadcrumbSchema, graphSchema, webPageSchema } from "@/lib/schema";

const servicesDescription =
  "Verdantia services for practical AI training, team workshops, adoption support, and AI video social ad concept work.";

export const metadata = pageMetadata({
  title: "Services | Verdantia Practical AI Support",
  description: servicesDescription,
  path: "/services",
});

const servicePrinciples = [
  "Start with the lightest useful support, not a bloated programme.",
  "Practise on real team work so the outputs survive after the session.",
  "Keep risk, review, and judgement visible before automation enters the room.",
] as const;

export default function ServicesPage() {
  return (
    <main id="main" className="inner-page services-page">
      <JsonLd
        data={graphSchema([
          webPageSchema({
            name: "Verdantia Services",
            description: servicesDescription,
            path: "/services",
          }),
          breadcrumbSchema([
            { name: "Home", path: "/" },
            { name: "Services", path: "/services" },
          ]),
        ])}
      />

      <PageHero
        kicker="Services"
        title="Practical AI support, shaped around the work."
        visual="capabilities"
        asset="offers"
        meta={["Briefings", "Workshops", "Adoption support", "AI video ads"]}
        actions={
          <>
            <ButtonLink href="/offers">Compare current offers</ButtonLink>
            <ButtonLink href="/contact?enquiryType=Other" variant="secondary">
              Ask where to start
            </ButtonLink>
          </>
        }
      >
        <p>
          Verdantia services are intentionally packaged as clear offers: short alignment briefings, hands-on workshops, adoption support, and creative AI video concept work. Use this page as the simple services doorway; use the offers page when you need the detail.
        </p>
      </PageHero>

      <section className="section generated-asset-section services-asset-section" aria-labelledby="services-image-heading">
        <figure className="shell generated-asset-figure">
          <EditorialImage
            assetKey="servicesWorkingTable"
            fill
            priority
            sizes="(max-width: 900px) 92vw, 84vw"
          />
          <figcaption id="services-image-heading">Four service lanes: briefing, workshop, adoption support, and creative storyboard work.</figcaption>
        </figure>
      </section>

      <section className="section capability-index-section services-offers-section" aria-labelledby="services-offers-heading">
        <div className="shell section-heading">
          <p className="section-kicker">Current service routes</p>
          <h2 id="services-offers-heading">Choose the smallest useful next step.</h2>
          <p>
            The offer ladder keeps the service conversation practical: baseline first, practice when ready, adoption support only when the team has real workflow questions.
          </p>
        </div>

        <div className="shell capability-catalog offer-catalog" role="list" aria-label="Verdantia services">
          {offers.map((offer) => (
            <Link className="capability-card" href={offer.href} key={offer.slug} role="listitem">
              <span>{offer.level}</span>
              <h3>{offer.title}</h3>
              <p>{offer.summary}</p>
              <ul aria-label={`${offer.title} service facts`}>
                <li>{offer.duration}</li>
                <li>{offer.priceDisplay}</li>
                <li>{offer.intensity}</li>
              </ul>
              <small>{offer.bestFor}</small>
            </Link>
          ))}
        </div>
      </section>

      <section className="section product-principles-section services-principles-section" aria-labelledby="services-principles-heading">
        <div className="shell product-principles">
          <div>
            <p className="section-kicker">Service principle</p>
            <h2 id="services-principles-heading">Support should make adoption clearer, not heavier.</h2>
          </div>
          <ul>
            {servicePrinciples.map((principle) => (
              <li key={principle}>{principle}</li>
            ))}
          </ul>
        </div>
      </section>

      <section className="section final-cta compact-cta" aria-labelledby="services-cta">
        <div className="shell final-cta-inner">
          <p className="section-kicker">Services enquiry</p>
          <h2 id="services-cta">Not sure which service fits?</h2>
          <p>
            Send a short note about the team, the current AI use, and the work you want to improve. Verdantia can point you to the lightest useful starting point.
          </p>
          <ButtonLink href="/contact?enquiryType=Other" variant="light">
            Start a services enquiry
          </ButtonLink>
        </div>
      </section>
    </main>
  );
}

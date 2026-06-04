import { verdantiaAssets } from "@/lib/assets";
import { enquiryTypes, offerPages, offers, videoAdOffer } from "@/lib/site";

type EnquiryType = (typeof enquiryTypes)[number];
type TeamOffer = (typeof offers)[number];
type AssetKey = keyof typeof verdantiaAssets;

type Assert<T extends true> = T;

type NormalizedOfferContract = {
  slug: string;
  path: `/offers/${string}`;
  href: `/offers/${string}`;
  contactHref: string;
  enquiryType: EnquiryType;
  duration: string;
  bestFor: string;
  inRoom: readonly string[];
  practice: readonly string[];
  outputs: readonly string[];
  nextStep: string;
  detail: {
    seo: {
      title: string;
      description: string;
    };
    hero: {
      kicker: string;
      title: string;
      body: string;
      meta: readonly string[];
      assetKey: AssetKey;
    };
    faqs: readonly {
      question: string;
      answer: string;
    }[];
  };
};

export type OffersExposeNormalizedDetailFields = Assert<TeamOffer extends NormalizedOfferContract ? true : false>;
export type VideoOfferExposesNormalizedFields = Assert<typeof videoAdOffer extends NormalizedOfferContract ? true : false>;

const normalizedOffers = offerPages;

function assertNonEmpty(value: string, label: string) {
  if (!value.trim()) throw new Error(`${label} must not be empty`);
}

normalizedOffers.forEach((offer) => {
  if (!offer.path.startsWith("/offers/")) {
    throw new Error(`${offer.title} path must stay under /offers/`);
  }

  if (offer.href !== offer.path) {
    throw new Error(`${offer.title} href must match path`);
  }

  const expectedContactHref = `/contact?enquiryType=${encodeURIComponent(offer.enquiryType)}`;
  if (offer.contactHref !== expectedContactHref) {
    throw new Error(`${offer.title} contactHref must use its exact enquiryTypes value`);
  }

  assertNonEmpty(offer.duration, `${offer.title} duration`);
  assertNonEmpty(offer.bestFor, `${offer.title} bestFor`);
  assertNonEmpty(offer.nextStep, `${offer.title} nextStep`);
  assertNonEmpty(offer.detail.seo.title, `${offer.title} SEO title`);
  assertNonEmpty(offer.detail.seo.description, `${offer.title} SEO description`);

  if (!offer.inRoom.length) throw new Error(`${offer.title} must expose inRoom activities`);
  if (!offer.practice.length) throw new Error(`${offer.title} must expose practice items`);
  if (!offer.outputs.length) throw new Error(`${offer.title} must expose outputs`);
  if (!offer.detail.faqs.length) throw new Error(`${offer.title} must expose detail FAQ items`);
  if (!verdantiaAssets[offer.detail.hero.assetKey]) {
    throw new Error(`${offer.title} must use a manifest-backed hero asset`);
  }
});

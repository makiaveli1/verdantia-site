import Image from "next/image";
import type { CSSProperties } from "react";
import { verdantiaAssets, type VerdantiaAssetKey } from "@/lib/assets";

type EditorialImageProps = {
  assetKey: VerdantiaAssetKey;
  className?: string;
  imageClassName?: string;
  sizes?: string;
  priority?: boolean;
  fill?: boolean;
  decorative?: boolean;
};

export function EditorialImage({
  assetKey,
  className,
  imageClassName,
  sizes = "(max-width: 760px) 100vw, (max-width: 1120px) 92vw, 60vw",
  priority,
  fill = true,
  decorative,
}: EditorialImageProps) {
  const asset = verdantiaAssets[assetKey];
  const isPriority = priority ?? asset.loading === "priority";
  const shouldDecorate = decorative ?? asset.role === "decorative";
  const alt = shouldDecorate ? "" : asset.alt;

  const cropPosition = {
    "full-bleed": "center",
    center: "center",
    "object-left": "left center",
    "object-right": "right center",
    contain: "center",
  }[asset.crop];
  const imageClass = [imageClassName, `editorial-image editorial-image-${asset.aspect}`, `editorial-image-crop-${asset.crop}`]
    .filter(Boolean)
    .join(" ");
  const imageStyle = { objectPosition: cropPosition } satisfies CSSProperties;

  const image = (
    <Image
      className={imageClass}
      src={asset.src}
      alt={alt}
      width={fill ? undefined : asset.width}
      height={fill ? undefined : asset.height}
      fill={fill || undefined}
      priority={isPriority}
      loading={isPriority ? undefined : "lazy"}
      sizes={sizes}
      style={imageStyle}
      data-asset-key={assetKey}
      data-asset-aspect={asset.aspect}
      data-asset-crop={asset.crop}
    />
  );

  if (!className) return image;

  return (
    <div
      className={className}
      aria-hidden={alt === "" ? true : undefined}
      data-asset-key={assetKey}
      data-asset-aspect={asset.aspect}
      data-asset-crop={asset.crop}
    >
      {image}
    </div>
  );
}

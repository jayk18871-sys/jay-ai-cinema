import uuid
from datetime import datetime, timezone


class AdEngine:

    def __init__(self):
        self.name = "JAY AI CINEMA X PRO MAX"
        self.version = "5.0"

        self.platforms = ["YouTube", "Instagram", "TikTok", "Facebook", "TV"]
        self.durations = [15, 30, 60]
        self.styles = [
            "Realistic Stick",
            "Cinematic 3D Cartoon",
            "Animal Cartoon",
            "Realistic 3D"
        ]
        self.qualities = ["HD", "4K", "8K"]

        self.cameras = [
            "Wide establishing shot",
            "Medium shot",
            "Close-up",
            "Product hero shot",
            "Lifestyle shot",
            "Call-to-action end card"
        ]

        self.aspect_ratios = {
            "YouTube": "16:9",
            "Facebook": "16:9",
            "TV": "16:9",
            "Instagram": "9:16",
            "TikTok": "9:16"
        }

    def generate_ad(
        self,
        brand,
        product,
        platform="YouTube",
        duration=15,
        style="Cinematic 3D Cartoon",
        language="Hindi",
        quality="HD",
        target_audience="",
        call_to_action="Buy now",
        description=""
    ):

        if not brand.strip():
            raise ValueError("Brand name is required")

        if not product.strip():
            raise ValueError("Product is required")

        if platform not in self.platforms:
            raise ValueError("Invalid ad platform")

        if duration not in self.durations:
            raise ValueError("Choose 15, 30 or 60 seconds")

        if style not in self.styles:
            raise ValueError("Invalid video style")

        if quality not in self.qualities:
            raise ValueError("Invalid video quality")

        ad_id = str(uuid.uuid4())

        shot_count = duration // 5
        storyboard = []

        for i in range(1, shot_count + 1):

            camera = self.cameras[(i - 1) % len(self.cameras)]

            storyboard.append({
                "shot": i,
                "duration_seconds": 5,
                "title": f"{brand} {product} - Shot {i}",
                "camera": camera,
                "visual_style": style,
                "prompt": (
                    f"Create a 5 second {style} ad shot for "
                    f"{brand} ({product}) on {platform}. "
                    f"{camera}. "
                    f"Target audience: {target_audience or 'general audience'}. "
                    f"Language: {language}. "
                    f"Story: {description or 'show the product in action'}. "
                    f"End the ad with the call to action: {call_to_action}. "
                    "Keep brand consistency, cinematic lighting and "
                    "smooth animation."
                )
            })

        return {
            "ad_id": ad_id,
            "brand": brand,
            "product": product,
            "platform": platform,
            "aspect_ratio": self.aspect_ratios[platform],
            "duration_seconds": duration,
            "style": style,
            "language": language,
            "quality": quality,
            "target_audience": target_audience,
            "call_to_action": call_to_action,
            "description": description,
            "total_shots": len(storyboard),
            "storyboard": storyboard,
            "status": "PLAN_CREATED",
            "video_generated": False,
            "video_url": None,
            "created_at": datetime.now(timezone.utc).isoformat()
        }


ad_engine = AdEngine()

class InstagramIntentResolver:

    def resolve(self, text: str):

        text = text.lower()

        if "reel" in text or "instagram" in text:
            return {
                "type": "instagram_reel",
                "query": text
            }

        return {
            "type": "unknown",
            "query": text
        }
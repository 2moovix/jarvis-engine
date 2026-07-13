class ContentUnderstandingEngine:

    def analyze(self, reel_text):

        text = str(reel_text).lower()

        idea = "unknown"

        if "automation" in text:
            idea = "automation tools"

        if "github" in text:
            idea = "github project"

        if "ai" in text:
            idea = "ai system"

        return {
            "idea": idea,
            "keywords": text.split()
        }
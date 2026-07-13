from connectors.instagram.models.reel import Reel


class ReelParser:

    def parse(self, raw: dict) -> Reel:

        """
        Transform Instagram raw data → structured Reel object
        """

        try:

            reel = Reel(
                id=str(raw.get("id", "")),
                caption=raw.get("caption", "") or "",
                author=self._extract_author(raw),
                url=self._build_url(raw)
            )

            return reel

        except Exception as e:

            print("❌ ReelParser error:", e)

            return Reel(
                id="error",
                caption="",
                author="unknown",
                url=""
            )

    # =====================================================
    # AUTHOR EXTRACTION
    # =====================================================
    def _extract_author(self, raw: dict) -> str:

        if isinstance(raw.get("user"), dict):
            return raw["user"].get("username", "unknown")

        return raw.get("user", "unknown")

    # =====================================================
    # URL BUILDER
    # =====================================================
    def _build_url(self, raw: dict) -> str:

        code = raw.get("code")

        if not code:
            return ""

        if "http" in str(code):
            return code

        return f"https://www.instagram.com/reel/{code}"
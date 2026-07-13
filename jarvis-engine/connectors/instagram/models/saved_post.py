from dataclasses import dataclass


@dataclass
class SavedPost:

    id: str
    caption: str
    media_type: str
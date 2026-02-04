from pydantic import BaseModel
from typing import Dict

class ShayariRequest(BaseModel):
    text: str
    pause_config: Dict[str, float] = {
        "line_pause": 1.0,
        "ellipsis_pause": 0.6,
        "comma_pause": 0.3,
        "fullstop_pause": 0.8
    }
    speed: float = 0.95

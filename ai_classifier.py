import os
from config import CATEGORIES

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")


LLAMA_MODEL_PATH = os.getenv("LLAMA_MODEL_PATH")
LLAMA_TEMPERATURE = float(os.getenv("LLAMA_TEMPERATURE", "0.1"))
LLAMA_MAX_TOKENS = int(os.getenv("LLAMA_MAX_TOKENS", "10"))
LLAMA_TOP_P = float(os.getenv("LLAMA_TOP_P", "0.9"))

STUDY_KEYWORDS = [
    "study",
    "tutorial",
    "course",
    "lecture",
    "lesson",
    "learn",
    "education",
    "study with me",
    "learn python",
]
GAME_KEYWORDS = [
    "game",
    "gameplay",
    "let's play",
    "playthrough",
    "highlights",
    "montage",
    "clip",
    "esports",
    "game clips",
]

_llama = None



def _get_llama():
    global _llama

    if _llama is not None:
        return _llama

    if not LLAMA_MODEL_PATH:
        raise RuntimeError("Missing LLAMA_MODEL_PATH")

    try:
        from llama_cpp import Llama
    except ImportError as exc:
        raise RuntimeError(
            "llama_cpp is not installed. Install with `pip install llama-cpp-python` or use keyword fallback."
        ) from exc

    _llama = Llama(
        model_path=LLAMA_MODEL_PATH,
        n_ctx=2048
    )

    return _llama


# ======================
# PROMPT
# ======================

def _build_prompt(app_name, window_title):
    categories = ", ".join(list(CATEGORIES.keys()) + ["other"])

    return f"""
You are a strict classifier.

Choose ONLY ONE word from:
{categories}

Rules:
- Only output one word
- No explanation
- No punctuation

App: {app_name}
Title: {window_title}

Answer:
""".strip()



def _clean(text):
    if not text:
        return None

    text = text.strip().lower()
    text = text.replace(".", "").replace(",", "")
    return text.split()[0]

def _gemini_classify(app_name, window_title=""):
    if not GEMINI_API_KEY:
        return None
    try:
        from google import genai
    except ImportError:
        return None

    try:
        client = genai.Client(api_key=GEMINI_API_KEY)
        prompt = _build_prompt(app_name, window_title)
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
        )
        result = _clean(response.text)
        if result in CATEGORIES or result == "other":
            return result
    except Exception:
        return None
    return None

def _keyword_classify(app_name, window_title=""):
    search_string = f"{app_name} {window_title}".lower()

    for keyword in STUDY_KEYWORDS:
        if keyword in search_string:
            return "study"

    for keyword in GAME_KEYWORDS:
        if keyword in search_string:
            return "game"

    for category, keywords in CATEGORIES.items():
        for keyword in keywords:
            if keyword.lower() in search_string:
                return category
    return "other"



def classify_app(app_name, window_title=""):
    if not app_name and not window_title:
        return "other"
    
    gemini_result = _gemini_classify(app_name, window_title)
    if gemini_result is not None:
        return gemini_result

    prompt = _build_prompt(app_name, window_title)

    try:
        llm = _get_llama()
        response = llm(
            prompt,
            max_tokens=LLAMA_MAX_TOKENS,
            temperature=LLAMA_TEMPERATURE,
            top_p=LLAMA_TOP_P,
            stop=[]
        )
        raw = response["choices"][0]["text"]
        result = _clean(raw)
        if result in CATEGORIES or result == "other":
            return result
    except Exception:
        pass

    return _keyword_classify(app_name, window_title)


# ======================
# OPTIONAL HELPERS
# ======================

def classify_from_full_title(full_title):
    if not full_title:
        return "other"

    parts = full_title.split(" | ", 1)
    app_name = parts[0]
    window_title = parts[1] if len(parts) > 1 else ""

    return classify_app(app_name, window_title)


def get_all_categories():
    return list(CATEGORIES.keys()) + ["other"]
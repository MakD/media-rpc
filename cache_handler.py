# Cache files
import json
import os

COVER_CACHE_FILE = "cover_cache.json"
POSTER_CACHE_FILE = "poster_cache.json"
LIBRARY_CACHE_FILE = "library_cache.json"
MAX_CACHE_SIZE = 2000

library_cache = {}
cover_cache = {}
poster_cache = {}


def _load_json(path):
    if not os.path.exists(path):
        return {}
    try:
        with open(path) as f:
            return json.load(f)
    except (OSError, ValueError) as e:
        print(f"[Cache] Failed to load {path}, starting empty: {e}")
        return {}


def _save_json(path, cache):
    enforce_cache_limit(cache, max_size=MAX_CACHE_SIZE)
    try:
        with open(path, "w") as f:
            json.dump(cache, f)
    except (OSError, TypeError, ValueError) as e:
        print(f"[Cache] Failed to save {path}: {e}")


# SYSTEM UTILS
def load_caches():
    global cover_cache, poster_cache, library_cache
    cover_cache = _load_json(COVER_CACHE_FILE)
    library_cache = _load_json(LIBRARY_CACHE_FILE)
    poster_cache = _load_json(POSTER_CACHE_FILE)


def enforce_cache_limit(cache_dict, max_size=MAX_CACHE_SIZE):
    while len(cache_dict) > max_size:
        oldest_key = next(iter(cache_dict))
        del cache_dict[oldest_key]


def get_poster_cache_key(cache_key):
    return poster_cache.get(cache_key)


def set_poster_cache_key(cache_key, value):
    poster_cache[cache_key] = value
    save_poster_cache()


def save_poster_cache():
    _save_json(POSTER_CACHE_FILE, poster_cache)


def get_cover_cache_key(cache_key):
    return cover_cache.get(cache_key)


def set_cover_cache_key(cache_key, value):
    cover_cache[cache_key] = value
    save_cover_cache()


def save_cover_cache():
    _save_json(COVER_CACHE_FILE, cover_cache)


def get_library_cache_key(cache_key):
    return library_cache.get(cache_key)


def set_library_cache_key(cache_key, value):
    library_cache[cache_key] = value
    save_library_cache()


def save_library_cache():
    _save_json(LIBRARY_CACHE_FILE, library_cache)

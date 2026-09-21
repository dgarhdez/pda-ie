# API Operations - Quick Reference

## 1. Making Requests

### Basic GET request
```python
import requests

response = requests.get(url, params=params, timeout=10)

if response.status_code == 200:
    data = response.json()
else:
    print(f"Error: {response.status_code}")
```

### With query parameters
```python
url = "https://api.example.com/search"
params = {"q": "python", "limit": 10}
response = requests.get(url, params=params)
```

### With headers (for authenticated APIs)
```python
headers = {
    "Authorization": "Bearer YOUR_TOKEN",
    "accept": "application/json"
}
response = requests.get(url, headers=headers)
```

## 2. JSON Parsing & Navigation

### Access nested data
```python
data = response.json()

# Simple key
title = data['title']

# Nested key
author = data['book']['author']['name']

# List inside dict
first_genre = data['genres'][0]['name']

# All genres as string
genres_str = ', '.join(g['name'] for g in data['genres'])
```

### Safe access with .get()
```python
# Returns None if key doesn't exist
pages = data.get('pages')

# Returns default if key doesn't exist
author = data.get('author_name', ['Unknown'])[0]
pages = data.get('number_of_pages', 0)
subjects = data.get('subjects', [])
```

### Handle nested dicts/strings (common pattern)
```python
# Some APIs return either a string or a dict with 'value'
description = data.get('description')
if isinstance(description, dict):
    description = description.get('value', '')
elif description is None:
    description = ''
```

## 3. Error Handling

### Basic try/except
```python
def safe_request(url):
    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            return response.json()
        elif response.status_code == 404:
            print("Resource not found")
        elif response.status_code == 429:
            print("Rate limited - slow down!")
        else:
            print(f"Error {response.status_code}")

        return None

    except requests.exceptions.Timeout:
        print("Request timed out")
        return None
    except requests.exceptions.ConnectionError:
        print("Connection failed")
        return None
    except requests.exceptions.RequestException as e:
        print(f"Request error: {e}")
        return None
```

### Exponential backoff for retries
```python
import time

def request_with_retry(url, max_retries=3):
    for attempt in range(max_retries):
        response = requests.get(url)

        if response.status_code == 200:
            return response.json()

        if response.status_code in [429, 500, 502, 503]:
            wait_time = 2 ** attempt  # 1, 2, 4 seconds
            print(f"Retrying in {wait_time}s...")
            time.sleep(wait_time)
        else:
            return None

    return None
```

## 4. Building DataFrames

### From API response
```python
import pandas as pd

def search_to_df(query, limit=20):
    response = requests.get(url, params={"q": query, "limit": limit})
    data = response.json()

    books = []
    for doc in data.get('docs', []):
        authors = doc.get('author_name', [])
        books.append({
            'title': doc.get('title'),
            'author': authors[0] if authors else None,
            'year': doc.get('first_publish_year'),
            'has_fulltext': doc.get('has_fulltext', False)
        })

    return pd.DataFrame(books)
```

### Combine multiple DataFrames
```python
genres = ["fantasy", "mystery", "romance"]
all_dfs = []

for genre in genres:
    df = search_to_df(genre, limit=20)
    df['genre'] = genre
    all_dfs.append(df)
    time.sleep(0.3)

combined_df = pd.concat(all_dfs, ignore_index=True)
```

## 5. Pagination

### Offset-based pagination
```python
def fetch_all(query, max_results=100):
    all_items = []
    page_size = 20
    offset = 0

    while len(all_items) < max_results:
        params = {"q": query, "limit": page_size, "offset": offset}
        response = requests.get(url, params=params)
        data = response.json()

        items = data.get('docs', [])
        if not items:
            break  # No more results

        all_items.extend(items)
        offset += page_size

        print(f"Fetched {len(all_items)}/{max_results}...")
        time.sleep(0.3)  # Rate limiting

    return all_items[:max_results]
```

### Page-based pagination
```python
def fetch_pages(query, num_pages=5):
    all_items = []

    for page in range(1, num_pages + 1):
        params = {"q": query, "page": page}
        response = requests.get(url, params=params)
        data = response.json()

        all_items.extend(data.get('results', []))
        time.sleep(0.3)

    return all_items
```

## 6. Caching

### Simple in-memory cache
```python
cache = {}

def cached_request(url):
    if url in cache:
        return cache[url]

    response = requests.get(url)
    if response.status_code == 200:
        cache[url] = response.json()
        return cache[url]

    return None
```

### Cache with expiration
```python
import time

timed_cache = {}

def cached_request_ttl(url, ttl=300):
    current_time = time.time()

    if url in timed_cache:
        entry = timed_cache[url]
        if current_time - entry['timestamp'] < ttl:
            return entry['data']

    response = requests.get(url)
    if response.status_code == 200:
        timed_cache[url] = {
            'data': response.json(),
            'timestamp': current_time
        }
        return timed_cache[url]['data']

    return None
```

## 7. Rate Limiting

### Simple delay between requests
```python
for item in items:
    result = make_request(item)
    time.sleep(0.5)  # 500ms delay
```

### Batch processing with progress
```python
def batch_fetch(ids, delay=0.5):
    results = []
    successes = 0
    failures = 0

    for i, item_id in enumerate(ids, 1):
        print(f"Fetching {i}/{len(ids)}...")

        result = make_request(item_id)
        if result:
            results.append(result)
            successes += 1
        else:
            failures += 1

        time.sleep(delay)

    print(f"Done: {successes} success, {failures} failed")
    return results
```

## 8. Common Patterns

### Reusable API function
```python
def search_books(query, limit=10):
    """Search for books by query."""
    try:
        response = requests.get(
            f"{BASE_URL}/search.json",
            params={"q": query, "limit": limit},
            timeout=10
        )

        if response.status_code != 200:
            return []

        data = response.json()

        return [
            {
                'title': doc.get('title'),
                'author': doc.get('author_name', ['Unknown'])[0],
                'year': doc.get('first_publish_year'),
                'key': doc.get('key')
            }
            for doc in data.get('docs', [])
        ]

    except requests.exceptions.RequestException:
        return []
```

### Enrich data from multiple endpoints
```python
def get_enriched_books(query, limit=10):
    # Step 1: Search
    books = search_books(query, limit)

    # Step 2: Enrich each book with details
    enriched = []
    for book in books:
        details = get_work_details(book['key'])
        time.sleep(0.5)

        enriched.append({
            **book,
            'description': details.get('description', '')[:200] if details else '',
            'subjects': details.get('subjects', [])[:5] if details else []
        })

    return pd.DataFrame(enriched)
```

### Display images from API
```python
from IPython.display import Image, display

def show_image(url, width=200):
    try:
        response = requests.get(url)
        if response.status_code == 200:
            display(Image(response.content, width=width))
    except Exception as e:
        print(f"Error: {e}")

# Build image URL
cover_url = f"https://covers.openlibrary.org/b/id/{cover_id}-M.jpg"
show_image(cover_url)
```

## Quick API Cheat Sheet

| Operation | Code |
|-----------|------|
| GET request | `requests.get(url, params=params)` |
| Check status | `response.status_code == 200` |
| Parse JSON | `data = response.json()` |
| Safe access | `data.get('key', default)` |
| First item | `items[0] if items else None` |
| Rate limit | `time.sleep(0.5)` |
| Timeout | `requests.get(url, timeout=10)` |

## Common Status Codes

| Code | Meaning | Action |
|------|---------|--------|
| 200 | Success | Process response |
| 400 | Bad Request | Check parameters |
| 401 | Unauthorized | Check API key |
| 403 | Forbidden | Check permissions |
| 404 | Not Found | Handle missing resource |
| 429 | Too Many Requests | Slow down, retry later |
| 500+ | Server Error | Retry with backoff |

## Key Imports

```python
import requests
import pandas as pd
import json
import time
from collections import Counter
from IPython.display import Image, display
```

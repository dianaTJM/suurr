# TwitterAPI.io Reference

## Quick Facts

| Item | Value |
|------|-------|
| Website | https://twitterapi.io |
| Free Credits | 5,000 credits on signup |
| Cost per tweet | 15 credits (~$0.00015) |
| Free tweets | ~333 tweets |
| No credit card required | ✅ Yes |

## Sign Up Flow

1. Go to https://twitterapi.io
2. Click "Get Started" or "Sign Up"
3. Enter email address
4. Verify email
5. Get API key from dashboard

## Posting via TwitterAPI.io

```bash
# Post a tweet
curl -X POST "https://api.twitterapi.io/twitter/v2/tweet" \
  -H "X-API-Key: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello from TwitterAPI.io!"}'

# Response format
{"data": {"id": "1234567890", "text": "Hello from TwitterAPI.io!"}}
```

## Python Example

```python
import requests

API_KEY = "YOUR_API_KEY"
url = "https://api.twitterapi.io/twitter/v2/tweet"
headers = {
    "X-API-Key": API_KEY,
    "Content-Type": "application/json"
}
data = {"text": "Test tweet from Python!"}

response = requests.post(url, json=data, headers=headers)
print(response.json())
```

## Checking Balance

```bash
curl "https://api.twitterapi.io/user/credits" \
  -H "X-API-Key: YOUR_API_KEY"
```

## ⚠️ Critical Limitation: Posting Requires Proxy

**TwitterAPI.io posting endpoints REQUIRE a residential proxy.** This is NOT optional.

From their API docs:
- `login_cookies` - required, obtained from `/twitter/user_login_v2`
- `proxy` - **REQUIRED**. Must be a high-quality residential proxy. Example: https://www.webshare.io/ (~$1/GB)

Without a proxy, posting will fail even with valid API key and credits.

## Cost Breakdown

| Action | Credits | USD (approx) |
|--------|---------|--------------|
| Read 1 tweet | 15 | $0.00015 |
| Post 1 tweet | 15 | $0.00015 |
| Profile lookup | 18 | $0.00018 |
| Free credits | 5,000 | ~$0.10 |

## Testing Results (June 2026)

- ✅ Read tweets: Works with API key only
- ❌ Post tweet: Fails with 404 - requires proxy + login_cookies
- ❌ Follow: Not tested

## Alternatives When Proxy Is a Blocker

If you don't want to buy a proxy, consider:
1. **X API Basic tier** ($100/month) - no proxy needed
2. **Manual posting** - post manually, get link
3. **Sorsa API** - read-only, $200 free credit

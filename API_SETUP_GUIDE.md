# Viora - Content Scheduler & Manager
## Setup Guide for Social Media API Integration

---

## Table of Contents
1. [Overview](#overview)
2. [Getting Started](#getting-started)
3. [Facebook & Instagram Setup](#facebook--instagram-setup)
4. [Configuration](#configuration)
5. [Testing](#testing)
6. [Troubleshooting](#troubleshooting)

---

## Overview

Viora currently runs in **Demo Mode** by default, which allows you to schedule and "post" content without real API credentials. To enable actual posting to Instagram and Facebook, you'll need to set up proper API credentials.

**Current Status:**
- ✅ Demo Mode: Posts show as "UPLOADED" but aren't sent to social media
- ❌ Real Posting: Requires API setup (see below)

---

## Getting Started

### Prerequisites
- Python 3.8+
- Facebook Business Account
- Meta Developer Account
- Instagram Business Account (connected to Facebook Page)

### Installation

```bash
# Clone/navigate to project
cd d:\svvv\content-scheduler\content-scheduler

# Install dependencies
pip install -r requirements.txt

# Create environment file (if not exists)
cp .env.example .env

# Run application
python app.py
```

---

## Facebook & Instagram Setup

### Step 1: Create a Facebook App

1. Go to [Facebook Developers](https://developers.facebook.com/)
2. Click **My Apps** → **Create App**
3. Choose **Business** as app type
4. Fill in app details:
   - **App Name**: Viora Content Scheduler
   - **App Purpose**: Select appropriate category
5. Click **Create App**

### Step 2: Get Your App Credentials

1. In App Dashboard, go to **Settings** → **Basic**
2. Note down:
   - **App ID** (you already have this: 875912998111228)
   - **App Secret** (you already have this: ff15f36a67d6701a2d7833d2dac55efb)

### Step 3: Set Up Instagram Graph API

1. In your Facebook App, add **Instagram Graph API** product
2. Go to **Roles** → **Admin Roles**
3. Add yourself as **Admin**

### Step 4: Connect Your Facebook Page

1. Go to **Settings** → **Basic**
2. Add **Page** product to your app
3. Go to **Tools** → **Graph Explorer**
4. Select your app from dropdown
5. Run this query to get your Facebook Page ID:
   ```
   GET /me/accounts
   ```
6. Note the **id** and **access_token** from the response

### Step 5: Get Instagram Business Account ID

**IMPORTANT: Replace {PAGE_ID} with your actual Page ID from Step 4**

1. In Graph Explorer, run this query:
   ```
   GET /YOUR_ACTUAL_PAGE_ID?fields=instagram_business_account
   ```
   
   **Example (replace with your real Page ID):**
   ```
   GET /1234567890123456?fields=instagram_business_account
   ```

2. You should get a response like:
   ```json
   {
     "instagram_business_account": {
       "id": "987654321987654"
     },
     "id": "1234567890123456"
   }
   ```

3. Note the **instagram_business_account.id** value - this is your `INSTAGRAM_IG_USER_ID`

**Troubleshooting this step:**
- ✓ Make sure you replaced {PAGE_ID} with your actual numeric Page ID
- ✓ Ensure your Instagram account is connected to this Facebook Page
- ✓ Check that you have Admin role on this Facebook Page
- ✓ Verify in Graph Explorer that you're using the correct access token

### Step 6: Generate Long-Lived Access Token

1. Run in Graph Explorer:
   ```
   GET /oauth/access_token?grant_type=fb_exchange_token&client_id={APP_ID}&client_secret={APP_SECRET}&fb_exchange_token={SHORT_LIVED_TOKEN}
   ```
2. Replace with your values
3. Note the returned long-lived token (valid for ~60 days)

---

## Configuration

### Update .env File

Edit `d:\svvv\content-scheduler\content-scheduler\.env`:

```env
# Existing settings
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///scheduler.db

# Facebook Credentials (you have these)
FACEBOOK_APP_ID=853963307081554
FACEBOOK_APP_SECRET=885b64b2689fe6bd28e7c601c3e0cff0

# Add these new values from setup above:
FACEBOOK_PAGE_ID=YOUR_PAGE_ID_HERE
FACEBOOK_ACCESS_TOKEN=YOUR_LONG_LIVED_TOKEN_HERE

# Instagram Credentials
INSTAGRAM_IG_USER_ID=YOUR_IG_BUSINESS_ACCOUNT_ID_HERE
INSTAGRAM_PAGE_ACCESS_TOKEN=YOUR_LONG_LIVED_TOKEN_HERE

# Application Settings
APP_BASE_URL=http://127.0.0.1:5000
```

### Example .env Configuration

```env
SECRET_KEY=viora_dev_secret_key_2025
DATABASE_URL=sqlite:///scheduler.db

FACEBOOK_APP_ID=853963307081554
FACEBOOK_APP_SECRET=885b64b2689fe6bd28e7c601c3e0cff0
FACEBOOK_PAGE_ID=1234567890123456
FACEBOOK_ACCESS_TOKEN=EAAxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

INSTAGRAM_IG_USER_ID=987654321987654
INSTAGRAM_PAGE_ACCESS_TOKEN=EAAxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

APP_BASE_URL=http://127.0.0.1:5000
```

---

## Testing

### Test Instagram Connection

1. **Create a test post** in Viora:
   - Title: "Test Post"
   - Platform: Instagram
   - Content: "Testing Viora integration"
   - Upload an image

2. **Click "Post Now"** button

3. **Check results**:
   - Success: Status changes to green "UPLOADED"
   - Error: Status shows red "FAILED" with error message

### Test Facebook Connection

Same process but select **Facebook** as platform.

### Enable Debug Mode

To see API errors in console:

1. Open `app.py`
2. Ensure `debug=True` in the Flask run command
3. Check terminal output for detailed error messages

---

## API Endpoints Reference

### Instagram Graph API
- **Create Media Container**: `POST /{IG_USER_ID}/media`
- **Publish Container**: `POST /{IG_USER_ID}/media_publish`
- **Get Insights**: `GET /{IG_USER_ID}/insights`

### Facebook Graph API
- **Post to Page**: `POST /{PAGE_ID}/feed`
- **Upload Photo**: `POST /{PAGE_ID}/photos`
- **Get Page Insights**: `GET /{PAGE_ID}/insights`

---

## Troubleshooting

### "Invalid Access Token" Error
- ✓ Token has expired (generate new long-lived token)
- ✓ Token doesn't have necessary permissions
- ✓ Token is for wrong app/page

**Solution:**
```bash
# Regenerate token using Graph Explorer
# Or update .env with new token
```

### "Invalid IG User ID" Error
- ✓ ID doesn't match Instagram Business Account
- ✓ Instagram account not connected to Facebook Page

**Solution:**
```bash
# Verify ID in Facebook App → Settings → Instagram
# Reconnect Instagram account to Page
```

### "Unsupported get request" Error (Graph API Error 100)
- ✓ You didn't replace `{PAGE_ID}` with your actual Page ID
- ✓ Your Page ID is incorrect
- ✓ Access token doesn't have permission to access this Page

**Solution:**
1. Get your actual Page ID:
   - In Graph Explorer, run: `GET /me/accounts`
   - Find your page in the results and note the exact numeric ID
   - Make sure it starts with numbers like: `1234567890123456`

2. Replace `{PAGE_ID}` with this ID in queries:
   ```
   # WRONG: GET /{PAGE_ID}?fields=instagram_business_account
   # RIGHT: GET /1234567890123456?fields=instagram_business_account
   ```

3. Verify access token:
   - In Graph Explorer, click **Access Token** 
   - Make sure it's showing your user token (not app token)
   - Token must have `pages_read_engagement` permission

### "Bad Request 400" Error
- ✓ Media URL not publicly accessible
- ✓ Missing required fields (caption, media_url, etc.)
- ✓ Media file format not supported

**Solution:**
- For local testing (http://127.0.0.1:5000), use ngrok tunnel:
  ```bash
  ngrok http 5000
  # Update APP_BASE_URL in .env to ngrok URL
  # Example: APP_BASE_URL=https://abcd1234.ngrok.io
  ```

### "Permission Denied" Error
- ✓ App/token doesn't have Instagram permissions
- ✓ User not admin of Facebook Page
- ✓ Instagram Business Account not properly set up

**Solution:**
1. Go to Facebook App → Roles → Admin Roles
2. Add yourself as Admin
3. Regenerate access token

### Post Uploads as "PENDING" Forever
- ✓ Scheduler not running
- ✓ Scheduled time is in future

**Solution:**
- Check APScheduler is running (check console logs)
- Set schedule time to current or past time for testing

### "No media_filename; Instagram Graph API requires media URL"
- ✓ Post has no image/video attached
- ✓ Media file wasn't uploaded properly

**Solution:**
- Ensure you select image when creating post
- Check file size (max 8MB recommended)
- Verify file format (.jpg, .png, .mp4, .mov)

---

## Demo Mode vs Production Mode

### Current Demo Mode
```python
if post.platform.lower() == "instagram":
    post.status = "uploaded"  # Simulates success
    flash("Post published to Instagram! (Demo Mode)", "success")
```

### Production Mode (with API)
```python
from social_api import post_to_instagram
res = post_to_instagram(post)  # Actually posts to Instagram
post.status = "uploaded"
flash("Post published to Instagram!", "success")
```

To switch from Demo to Production:
1. Add real API credentials to `.env`
2. Uncomment the import and function call in `app.py`
3. Restart Flask server

---

## Security Best Practices

⚠️ **IMPORTANT:**

1. **Never commit .env to Git**
   ```bash
   # Add to .gitignore
   echo ".env" >> .gitignore
   ```

2. **Use Long-Lived Tokens**
   - Short-lived tokens expire in ~1 hour
   - Long-lived tokens last ~60 days
   - Regenerate periodically

3. **Restrict Token Permissions**
   - Only grant necessary permissions
   - Remove old apps from Facebook account

4. **Use HTTPS in Production**
   - Change APP_BASE_URL to https://yourdomain.com
   - API requires secure connections for production

5. **Rotate Credentials Regularly**
   - Regenerate tokens monthly
   - Update .env file accordingly

---

## Advanced Configuration

### Multiple Facebook Pages

To post to multiple pages, modify `social_api.py`:

```python
def post_to_facebook(post, page_id=None):
    if not page_id:
        page_id = os.getenv("FACEBOOK_PAGE_ID")
    # ... rest of function
```

### Custom Hashtag Generation

Add to Post model:

```python
from ai_utils import generate_hashtags

post.hashtags = generate_hashtags(post.content)
```

### Scheduled Posting

Viora includes APScheduler for automatic posting:
- Runs every 30 seconds
- Checks for posts where scheduled_at <= now
- Automatically publishes to configured platforms

---

## Support & Documentation

- [Facebook Graph API Docs](https://developers.facebook.com/docs/graph-api/)
- [Instagram Graph API Docs](https://developers.facebook.com/docs/instagram-api/)
- [Meta Business Account Help](https://www.facebook.com/help/)

---

## Next Steps

1. ✅ Complete Facebook & Instagram setup above
2. ✅ Update `.env` with your credentials
3. ✅ Restart Flask server
4. ✅ Test posting from Viora dashboard
5. ✅ Monitor console for any errors
6. ✅ Adjust permissions if needed

---

**Last Updated**: November 22, 2025
**Version**: 1.0.0

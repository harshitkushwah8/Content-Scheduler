# Viora - Where to Find Each Credential & ID

## 🔍 Quick Reference Map

```
.env File Credential          Where to Find It              Source
═══════════════════════════════════════════════════════════════════════════════
SECRET_KEY                    → Generate yourself           (any random string)
DATABASE_URL                  → Keep as-is                  (local SQLite)
FACEBOOK_APP_ID               → Facebook Developer          (Step 1-2: App Dashboard)
FACEBOOK_APP_SECRET           → Facebook Developer          (Step 1-2: App Dashboard)
FACEBOOK_PAGE_ID              → Facebook Graph Explorer     (Step 4: Query /me/accounts)
FACEBOOK_ACCESS_TOKEN         → Facebook Graph Explorer     (Step 4 & 6: Generate token)
INSTAGRAM_IG_USER_ID          → Facebook Graph Explorer     (Step 5: Query Page)
INSTAGRAM_PAGE_ACCESS_TOKEN   → Same as Facebook token      (Step 6: Use same token)
APP_BASE_URL                  → Your running app            (localhost or ngrok)
```

---

## Step-by-Step Credential Finder

### 1️⃣ SECRET_KEY & DATABASE_URL
**Status**: ✅ Already Correct in Your .env

```
SECRET_KEY=viora_dev_secret_key_2025          ← Keep this (for app security)
DATABASE_URL=sqlite:///scheduler.db             ← Keep this (local database)
```

**You can skip these - they're already configured correctly.**

---

### 2️⃣ FACEBOOK_APP_ID & FACEBOOK_APP_SECRET

**Status**: ✅ Already Have These

You already have them in `.env`:
- `FACEBOOK_APP_ID=853963307081554`
- `FACEBOOK_APP_SECRET=885b64b2689fe6bd28e7c601c3e0cff0`

**Where they're from:**
1. Go to [Facebook Developers](https://developers.facebook.com/)
2. Click **My Apps**
3. Select your app named "Viora Content Scheduler" (or create if doesn't exist)
4. Go to **Settings** → **Basic**
5. You'll see:
   ```
   App ID: 853963307081554
   App Secret: 885b64b2689fe6bd28e7c601c3e0cff0
   ```

**✅ You already have these - no action needed**

---

### 3️⃣ FACEBOOK_PAGE_ID

**Status**: ❌ NEEDS YOUR REAL VALUE

Currently shows: `1234567890123456` (this is just an example!)

**How to find your real FACEBOOK_PAGE_ID:**

#### Method 1: Using Facebook Graph Explorer (EASIEST)

1. Go to [Facebook Graph Explorer](https://developers.facebook.com/tools/explorer)
2. Click the **app dropdown** (top-right) → Select your app
3. Click the **permission dropdown** → Make sure you're using your **User Token**
4. In the query box, type:
   ```
   GET /me/accounts
   ```
5. Click **Submit**
6. You'll see JSON response like:
   ```json
   {
     "data": [
       {
         "access_token": "EAA...",
         "category": "Small Business",
         "category_list": [...],
         "name": "My Page Name",
         "id": "1234567890123456",  ← THIS IS YOUR PAGE ID
         "tasks": ["ANALYZE", "CREATE_CONTENT", ...]
       }
     ],
     "paging": {...}
   }
   ```
7. Copy the numeric **id** value (e.g., `1234567890123456`)
8. Update `.env`:
   ```
   FACEBOOK_PAGE_ID=1234567890123456
   ```

#### Method 2: From Facebook Page URL

1. Go to your Facebook Page
2. Look at the URL: `https://www.facebook.com/yourpagename/`
3. The number after the page name in the URL is your ID
   - Or look for "Page ID" in Page Settings → Page Info

**⚠️ Important**: This MUST be a numeric ID like `1234567890123456`, not your page name

---

### 4️⃣ FACEBOOK_ACCESS_TOKEN

**Status**: ❌ NEEDS YOUR REAL TOKEN

Currently shows: `EAAxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (placeholder)

**This is a Long-Lived Access Token with permissions to post.**

#### How to generate:

##### Step 4a: Get Short-Lived Token First

1. Go to [Facebook Graph Explorer](https://developers.facebook.com/tools/explorer)
2. Ensure you're using the **User Token** (not App Token)
3. Click the **Access Token** button (middle area)
4. It will show your current token
5. **Copy** this token (this is short-lived, valid ~1 hour)

**It looks like**: `EAACYw3Fn6YkBAF...` (very long string starting with EAA)

##### Step 4b: Convert to Long-Lived Token (valid ~60 days)

1. Stay in Graph Explorer
2. In the query box, paste this (replacing placeholders):
   ```
   GET /oauth/access_token?grant_type=fb_exchange_token&client_id=853963307081554&client_secret=885b64b2689fe6bd28e7c601c3e0cff0&fb_exchange_token=YOUR_SHORT_LIVED_TOKEN
   ```

3. Replace `YOUR_SHORT_LIVED_TOKEN` with the token you copied in Step 4a
4. Click **Submit**
5. Response will show:
   ```json
   {
     "access_token": "EAACYw3Fn6YkBAEzL...",  ← COPY THIS
     "token_type": "bearer"
   }
   ```
6. Copy this new long-lived token
7. Update `.env`:
   ```
   FACEBOOK_ACCESS_TOKEN=EAACYw3Fn6YkBAEzL...
   ```

**⚠️ Important**: This token is sensitive - never share or commit to Git!

---

### 5️⃣ INSTAGRAM_IG_USER_ID

**Status**: ❌ NEEDS YOUR REAL VALUE

Currently shows: `987654321987654` (this is just an example!)

**This is your Instagram Business Account ID (different from Instagram username).**

#### How to find:

1. Make sure your Instagram account is **connected to your Facebook Page**
   - Go to Facebook Page → Settings → Instagram Accounts
   - Link your Instagram Business Account

2. Go to [Facebook Graph Explorer](https://developers.facebook.com/tools/explorer)
3. Query your Page to get Instagram account ID:
   ```
   GET /1234567890123456?fields=instagram_business_account
   ```
   (Replace `1234567890123456` with your FACEBOOK_PAGE_ID from Step 3)

4. Response will look like:
   ```json
   {
     "instagram_business_account": {
       "id": "987654321987654"  ← COPY THIS ID
     },
     "id": "1234567890123456"
   }
   ```

5. Copy the **id** from `instagram_business_account`
6. Update `.env`:
   ```
   INSTAGRAM_IG_USER_ID=987654321987654
   ```

**Common Issues:**
- ❌ "No instagram_business_account field" → Your Instagram isn't connected to this Page
- ❌ Error 100 "Unsupported get request" → You didn't replace `1234567890123456` with your REAL Page ID

---

### 6️⃣ INSTAGRAM_PAGE_ACCESS_TOKEN & APP_BASE_URL

**Status**: ⚠️ USE THE TOKEN FROM STEP 4

```
INSTAGRAM_PAGE_ACCESS_TOKEN=EAACYw3Fn6YkBAEzL...
                            ↑ SAME as FACEBOOK_ACCESS_TOKEN from Step 4
```

**Why the same token?** Both platforms use the same Meta Graph API and need the same access token with page permissions.

#### APP_BASE_URL

```
APP_BASE_URL=http://127.0.0.1:5000
```

**This is your Flask app running locally.** Keep as-is unless:
- You're deploying to production → use your real domain
- You're using ngrok tunnel → use ngrok URL (e.g., `https://abc123.ngrok.io`)

---

## 📋 Complete Credential Checklist

Print this and check off as you go:

```
□ SECRET_KEY                    ✅ Already set (keep as-is)
□ DATABASE_URL                  ✅ Already set (keep as-is)
□ FACEBOOK_APP_ID               ✅ Already set (keep as-is: 853963307081554)
□ FACEBOOK_APP_SECRET           ✅ Already set (keep as-is: 885b64b2689fe6bd28e7c601c3e0cff0)

□ FACEBOOK_PAGE_ID              ❌ TODO: Get from Graph Explorer /me/accounts
□ FACEBOOK_ACCESS_TOKEN         ❌ TODO: Generate long-lived token
□ INSTAGRAM_IG_USER_ID          ❌ TODO: Get from Graph Explorer {PAGE_ID}?fields=...
□ INSTAGRAM_PAGE_ACCESS_TOKEN   ✅ Copy from FACEBOOK_ACCESS_TOKEN after Step 6

□ APP_BASE_URL                  ✅ Already set (keep as-is)
```

---

## 🚀 Quick Action Plan

### Today's Tasks (30 minutes)

1. **Open [Facebook Graph Explorer](https://developers.facebook.com/tools/explorer)** in browser

2. **Get FACEBOOK_PAGE_ID** (5 min):
   ```
   Query: GET /me/accounts
   Result: Copy the "id" field
   ```

3. **Generate Long-Lived Access Token** (10 min):
   ```
   Query: GET /oauth/access_token?grant_type=fb_exchange_token&client_id=853963307081554&client_secret=885b64b2689fe6bd28e7c601c3e0cff0&fb_exchange_token=YOUR_TOKEN
   Result: Copy the access_token
   ```

4. **Get INSTAGRAM_IG_USER_ID** (5 min):
   ```
   Query: GET /YOUR_PAGE_ID?fields=instagram_business_account
   Result: Copy instagram_business_account.id
   ```

5. **Update .env** (5 min):
   ```env
   FACEBOOK_PAGE_ID=<paste Page ID>
   FACEBOOK_ACCESS_TOKEN=<paste long-lived token>
   INSTAGRAM_IG_USER_ID=<paste IG ID>
   INSTAGRAM_PAGE_ACCESS_TOKEN=<paste long-lived token>
   ```

6. **Restart Flask** and test!

---

## 🆘 Troubleshooting

### "Unsupported get request. Object with ID '{PAGE_ID}' does not exist"
→ You didn't replace `{PAGE_ID}` with your actual numeric Page ID. Use the ID from Step 1 query.

### "No instagram_business_account field in response"
→ Your Instagram account isn't connected to this Facebook Page. Go to Page Settings and link it.

### "Invalid access token"
→ Token expired or incorrect. Generate a new long-lived token (Step 4b).

### "Field [instagram_business_account] is not available on graph type [Page]"
→ Your app needs Instagram API permission. Add in App Roles → make sure you're admin.

---

## 📚 Reference Links

- [Facebook Graph API Explorer](https://developers.facebook.com/tools/explorer)
- [Facebook Developers Dashboard](https://developers.facebook.com/apps)
- [Meta Business Help](https://www.facebook.com/help/)
- [Graph API Docs](https://developers.facebook.com/docs/graph-api)

---

**Total Time to Complete**: ~30 minutes  
**Difficulty**: Easy (mostly copy-paste from Graph Explorer)  
**Support**: Check troubleshooting section if you get errors

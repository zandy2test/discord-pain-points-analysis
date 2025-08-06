# How to Extract Your Discord Token

## ⚠️ IMPORTANT SECURITY NOTE
- Your Discord token is like a password - NEVER share it publicly
- Only use it for this local project
- The token will expire if you log out of Discord

## Step-by-Step Instructions:

### 1. Open Discord in Browser
- Open Discord in your web browser (Chrome, Firefox, Edge, etc.)
- Make sure you're logged in to your account

### 2. Open Developer Tools
- Press **F12** or **Ctrl+Shift+I** (Windows)
- Alternatively: Right-click anywhere → "Inspect"

### 3. Navigate to Network Tab
- Click on the **Network** tab in Developer Tools
- If it's not visible, click on the >> arrows to see more tabs

### 4. Filter for Discord API Requests
- In the filter box, type: `/api`
- Refresh the Discord page (F5)

### 5. Find Your Token
- Click on any request that shows (like `channels` or `messages`)
- Click on the **Headers** tab in the right panel
- Scroll down to **Request Headers**
- Look for `authorization: ` 
- The long string after it is your token (starts with letters/numbers, no "Bearer" prefix)

### 6. Copy Your Token
- Triple-click to select the entire token
- Copy it (Ctrl+C)
- Save it temporarily in a text file

### Alternative Method (Console):
1. Open Developer Tools (F12)
2. Go to **Console** tab
3. Paste this code and press Enter:
```javascript
(webpackChunkdiscord_app.push([[''],{},e=>{m=[];for(let c in e.c)m.push(e.c[c])}]),m).find(m=>m?.exports?.default?.getToken).exports.default.getToken()
```
4. Copy the token that appears (without quotes)

## When You Have Your Token:
- Save it to a file called `discord_token.txt` in the project root
- Or just paste it when I ask for it in the next step

Ready? Let me know when you have your token!

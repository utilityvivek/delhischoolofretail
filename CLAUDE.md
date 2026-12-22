# Working on this repo

- **Publish the database rules every time they change.** The owner asked for this. Once a change to `firestore.rules` is merged to `main` and Cloudflare has deployed it, run `curl -X POST https://app.delhischoolofretail.com/api/rules`. The reply must have `"same": true` and a `site` value equal to this file's hash: `python3 -c "import hashlib;print(hashlib.sha256(open('firestore.rules').read().strip().encode()).hexdigest())"`. If `site` differs, the old deployment answered: wait and run it again.
- Pushing to `main` puts the site live within a minute, and the whole repo is served publicly. Don't commit anything secret.

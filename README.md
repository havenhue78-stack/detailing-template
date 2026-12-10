# Car detailing website template (ET/EN/RU)

One design, many clients. `index.html` and everything in `demos/` is generated, so edit the files in `src/` instead.

- `src/clients.json`: one entry per page: name, city, colours (`paint`), phone, hours, headline, reviews
- `src/text.js`: services, sample prices and all wording in three languages
- `src/template.html`: the design

After a change run `python3 build.py`. It rebuilds every page.

## Which page to send
- `index.html`: a finished example (the made-up business "Läige")
- `naidis/index.html`: the same site with a blank name ("Teie firma")

Only add a named page once someone buys.

## New named page
Copy an entry in `src/clients.json`, change the path (`demos/their-name/index.html`), name, city and colours, then build.

## Real client site
Use a copy of this repository. Fill in the real phone, email, address and hours, set `"demo": null`, put their real prices in `src/text.js`, and add real reviews as `"reviews": [{"name": "...", "stars": 5, "text": "..."}]`.

The quote form uses Netlify Forms. After the first deploy, open Forms in Netlify and add an email notification to the owner.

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

## Booking
Customers pick a day and time in the form. It arrives as a request and the owner confirms it, so the page does not know which times are already taken. Opening hours per weekday (0 = Sunday) can be set per client in `src/clients.json`, for example `"open": {"1": [8, 18], "6": [10, 15]}`. How many hours each service takes is the `TAKES` list in `src/template.html`.

# Film Diary

My own film diary: everything I've watched, with ratings, reviews, ranked lists and a watchlist.

**Live:** https://christopher25725-prog.github.io/Film-Diary/

## Install as an app

- **Chrome / Edge:** open the live link and use the install icon in the address bar.
- **Android:** browser menu → *Add to Home screen*.
- **iPhone / iPad:** Safari → Share → *Add to Home Screen*.

Installed, it opens in its own window and works offline. It updates itself the next time it's opened online.

## What's in it

- **Home** - the last film I watched, what I watched on this day in earlier years, and a pick from the watchlist
- **Diary** - every entry by month, first watches and rewatches
- **Films** - all films as posters, by rating, decade or number of viewings
- **Reviews** - every review in full, searchable
- **Lists** - my ranked lists with notes
- **Watchlist** - a film drops off by itself once it's logged
- **Stats** - ratings, decades, years, most viewings and films that grew on me
- **Posters** - with my own TMDB key, typed into the app under *Posters* (or taken over from Series Diary on the same device). Without it, posters are drawn from the title.

## Where the data comes from

- `entries.json`, `rated.json`, `lists.json` and `watchlist.json` come from my Letterboxd export of 24 December 2026.
- `new.json` holds what I've logged since; it's checked against my public Letterboxd diary once a day. `sync.json` says when.
- The app has no accounts and sends nothing anywhere, except film titles to TMDB to find posters. The TMDB key is never in this repo.

This product uses the TMDB API but is not endorsed or certified by TMDB.

# Film Diary

My own film diary: everything I've watched, with ratings, reviews, ranked lists and a watchlist.

**Live:** https://christopher25725-prog.github.io/Film-Diary/

## Install as an app

- **Chrome / Edge:** open the live link and use the install icon in the address bar.
- **Android:** browser menu → *Add to Home screen*.
- **iPhone / iPad:** Safari → Share → *Add to Home Screen*.

Installed, it opens in its own window and works offline. It updates itself the next time it's opened online.

## What's in it

- **Home** - the last film I watched fills the top of the page, and the whole app takes its colours from that picture; my shortest reviews, the year month by month, this day in earlier years, and a pick from the watchlist
- **Pictures everywhere** - every tab opens with a wide picture from a film that fits it, and takes its colours from that picture
- **Discover** - films I haven't logged, picked from my ratings and reviews, that I can stream in Germany on Netflix, HBO Max, Disney+ or Prime Video; plus my watchlist checked against those services
- **Cinema** - what's coming to German cinemas and whether it's worth the ticket for me
- **Analysis** - what my reviews say about my taste, what moves my stars, and my directors, actors and genres
- **Diary** - a big calendar with each film's poster on the day I watched it, month by month back to 2017, plus a search through everything
- **Films** - all films as posters, by rating, decade or number of viewings
- **Reviews** - every review in full, searchable
- **Lists** - my ranked lists with notes
- **Watchlist** - a film drops off by itself once it's logged
- **Stats** - ratings, decades, years, most viewings and films that grew on me
- **Posters** - with my own TMDB key, typed into the app under *Posters* (or taken over from Series Diary on the same device). Without it, posters are drawn from the title.

## Where the data comes from

- `entries.json`, `rated.json`, `lists.json` and `watchlist.json` come from my Letterboxd export of 24 December 2026.
- `new.json` holds what I've logged since; it's checked against my public Letterboxd diary once a day. `sync.json` says when.
- `picks.json`, `cinema.json` and `analysis.json` are written by Claude from my diary. Streaming availability comes from JustWatch through TMDB.
- The app has no accounts and sends nothing anywhere, except film titles to TMDB, to find posters, streaming services, cast and dates. The TMDB key is never in this repo.

This product uses the TMDB API but is not endorsed or certified by TMDB.

# AoE4 Tierlist Timeline

How well-known creators have rated each Age of Empires IV civ over time, with patch and DLC dates.

**Site:** https://wilkinsondarolt.github.io/aoe4-tierlists/

## Data

| File | Contents |
|---|---|
| [data/tier-lists.json](data/tier-lists.json) | Every tier list: date, creator, video link, timestamps, notes, and tiers from best to worst |
| [data/civs.json](data/civs.json) | Civs with release date, flag image and official page |
| [data/patches.json](data/patches.json) | Patches with date, official notes link, and per civ a link to its section, the number of listed changes and the first three |
| [data/releases.json](data/releases.json) | Launch and expansion dates with links |

Each file is also served from the site, for example:

```js
const lists = await fetch("https://wilkinsondarolt.github.io/aoe4-tierlists/data/tier-lists.json").then(r => r.json());
```

`tier-lists.json` entry:

```json
{
  "date": "2021-12-03",
  "creator": "Name",
  "video": "https://www.youtube.com/watch?v=...",
  "timestamps": { "Mongols": 95, "Rus": 312 },
  "notes": { "Mongols": "Why it got this tier" },
  "tiers": [{ "tier": "S", "civs": ["Mongols", "Rus"] }]
}
```

`timestamps` holds the second at which the video starts discussing each civ; `notes` paraphrases, in English, why the creator gave that tier, and skips civs where no clear reason was given. Both are empty for creators the site does not show. Dates are upload dates. Only general 1v1 lists are included. The site shows Beastyqt, VortiX, Valdy and Marinelord; the data also has Aussie_Drongo, Corvinus1, GKS, HunterHaydut and Jeando. `data.js` holds the same data in the compact form the page loads.

Unofficial fan project. Age of Empires IV and its flags are © Microsoft.

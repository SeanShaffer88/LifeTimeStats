<p align="center"><img src="logo.png" width="180" alt="LifeTimeStats logo"></p>

<h1 align="center">LifeTimeStats</h1>
<p align="center"><strong>Keep a lifetime journal of your WoW: Forever character activity.</strong></p>

<div align="center">

[English](README.md) · [Español](docs/i18n/README.es.md) · [Français](docs/i18n/README.fr.md) · [Deutsch](docs/i18n/README.de.md) · [Italiano](docs/i18n/README.it.md) · [Português (Brasil)](docs/i18n/README.pt-BR.md) · [Polski](docs/i18n/README.pl.md) · [日本語](docs/i18n/README.ja.md) · [简体中文](docs/i18n/README.zh-Hans.md)

[![Release](https://img.shields.io/github/v/release/SeanShaffer88/LifeTimeStats?label=release)](https://github.com/SeanShaffer88/LifeTimeStats/releases/tag/v1.31.0-forever) · [![Checks](https://github.com/SeanShaffer88/LifeTimeStats/actions/workflows/release.yml/badge.svg?branch=main)](https://github.com/SeanShaffer88/LifeTimeStats/actions/workflows/release.yml) · [![Game](https://img.shields.io/badge/WoW-Forever%201.60.1-blue)](README.md) · [![License](https://img.shields.io/badge/license-GPL--3.0--or--later-blue)](LICENSE)

[Download ZIP](https://github.com/SeanShaffer88/LifeTimeStats/releases/download/v1.31.0-forever/LifeTimeStats-1.31.0-forever.zip) · [Release notes](https://github.com/SeanShaffer88/LifeTimeStats/releases/tag/v1.31.0-forever)

</div>

**Current release: 1.31.0-forever.** Version 1.31.0-forever improves login and account-view refresh, corrects the CSV help and adds a confirmed Reset settings action that keeps statistics. The addon targets Forever 1.60.1, interface 16001. Earlier screenshots remain in-game historical references; the release notes do not claim a new live-client test.

The localized quick guides are machine-assisted and await native-language review. They do not imply a localized addon interface. The English documentation remains the detailed reference.

See what your WoW: Forever characters have done, from exploration to dungeons and combat.

**On this page:** [Start here](#start-here) · [Guide](#help-and-reference)

## Start here

Download the add-on ZIP, then start with the character dashboard. See the full reference for the rest of the counters and views.

[Downloads](https://github.com/SeanShaffer88/LifeTimeStats/releases)

![LifeTimeStats character dashboard](docs/screenshots/ingame-overview.jpg)

## Download
Get `LifeTimeStats-1.31.0-forever.zip` from the [Releases](https://github.com/SeanShaffer88/LifeTimeStats/releases) page and unzip it into `World of Warcraft\_forever_\Interface\AddOns\`. Keep the addon folder named `LifeTimeStats`.

The earlier 1.30.0 release recorded 24 offline regression suites, including seven focused Journal writing cases. See the 1.31.0-forever release notes and changelog for the current update; these notes do not claim new live-client validation.

## Install

1. Download `LifeTimeStats-1.31.0-forever.zip`.
2. Unzip into `World of Warcraft\_forever_\Interface\AddOns\` so the folder is `AddOns\LifeTimeStats`.
3. Enable **LifeTimeStats** on the AddOns screen.

Upgrading from any earlier version keeps all your existing stats.

## Help and reference

<details>
<summary>Usage and troubleshooting</summary>

![LifeTimeStats](https://raw.githubusercontent.com/SeanShaffer88/LifeTimeStats/main/logo.png)

# LifeTimeStats Adventure Journal

Lifetime statistics for your character in **World of Warcraft: Forever**. Install it once and it keeps counting for as long as you play: steps taken, times jumped, unique NPCs met, dungeon and raid bosses killed, fastest times, longest corpse runs, biggest falls survived, every dodge and parry, and hundreds more. Some of it is useful. A lot of it is gloriously useless.

- **Author:** Malikor
- **Client:** WoW: Forever (interface 16001, build 1.60.1)
- **License:** GPL-3.0-or-later (see `LICENSE`)
- **Tracks:** 992 statistics, top lists, fastest times, uniques and firsts, plus a **dungeon book** for all 35 Forever dungeons and 3 raids (bosses found, full clears, fastest clear, runs under or over level), an **Adventurer score**, play-session history with CSV export, peak character stats and battleground scoreboards

![The overview in the Lifetime Stats skin, in game](https://raw.githubusercontent.com/SeanShaffer88/LifeTimeStats/main/docs/screenshots/ingame-overview.jpg)

| | |
|---|---|
| ![Travel](https://raw.githubusercontent.com/SeanShaffer88/LifeTimeStats/main/docs/screenshots/ingame-travel.jpg)<br>Travel: sections in the table and as tabs on the right | ![Characters](https://raw.githubusercontent.com/SeanShaffer88/LifeTimeStats/main/docs/screenshots/ingame-characters.jpg)<br>Characters |
| ![Achievements](https://raw.githubusercontent.com/SeanShaffer88/LifeTimeStats/main/docs/screenshots/ingame-achievements.jpg)<br>Achievements, with their categories as tabs | |

In-game screenshots from 1.25.1, Lifetime Stats skin, Tauren Druid at level 10.

**Other skins (1.26.0, in game):**

| | |
|---|---|
| ![Stone & Gold](https://raw.githubusercontent.com/SeanShaffer88/LifeTimeStats/main/docs/screenshots/skin-stone.jpg)<br>Stone & Gold (Altoholic style): Combat | ![Adventure Journal](https://raw.githubusercontent.com/SeanShaffer88/LifeTimeStats/main/docs/screenshots/skin-journal.jpg)<br>Adventure Journal (Dungeon Journal style): Adventure |

<details>
<summary><b>More screenshots (every page, from the earlier dark skin)</b></summary>

| | |
|---|---|
| ![Travel](https://raw.githubusercontent.com/SeanShaffer88/LifeTimeStats/main/docs/screenshots/travel.png)<br>Travel | ![Combat](https://raw.githubusercontent.com/SeanShaffer88/LifeTimeStats/main/docs/screenshots/combat.png)<br>Combat |
| ![Deaths](https://raw.githubusercontent.com/SeanShaffer88/LifeTimeStats/main/docs/screenshots/deaths.png)<br>Deaths | ![Adventure](https://raw.githubusercontent.com/SeanShaffer88/LifeTimeStats/main/docs/screenshots/adventure.png)<br>Adventure |
| ![Wealth & Loot](https://raw.githubusercontent.com/SeanShaffer88/LifeTimeStats/main/docs/screenshots/wealth.png)<br>Wealth & Loot | ![Social & Silly](https://raw.githubusercontent.com/SeanShaffer88/LifeTimeStats/main/docs/screenshots/social.png)<br>Social & Silly |
| ![Adventurer's Life](https://raw.githubusercontent.com/SeanShaffer88/LifeTimeStats/main/docs/screenshots/adventurers-life.png)<br>Adventurer's Life | ![Records](https://raw.githubusercontent.com/SeanShaffer88/LifeTimeStats/main/docs/screenshots/records.png)<br>Records |
| ![Fastest & Uniques](https://raw.githubusercontent.com/SeanShaffer88/LifeTimeStats/main/docs/screenshots/fastest-uniques.png)<br>Fastest & Uniques | ![Top Lists](https://raw.githubusercontent.com/SeanShaffer88/LifeTimeStats/main/docs/screenshots/top-lists.png)<br>Top Lists |
| ![Timeline](https://raw.githubusercontent.com/SeanShaffer88/LifeTimeStats/main/docs/screenshots/timeline.png)<br>Timeline | ![Journal](https://raw.githubusercontent.com/SeanShaffer88/LifeTimeStats/main/docs/screenshots/journal.png)<br>Journal |
| ![Achievements](https://raw.githubusercontent.com/SeanShaffer88/LifeTimeStats/main/docs/screenshots/achievements.png)<br>Achievements | ![Compare](https://raw.githubusercontent.com/SeanShaffer88/LifeTimeStats/main/docs/screenshots/compare.png)<br>Compare |
| ![How it works](https://raw.githubusercontent.com/SeanShaffer88/LifeTimeStats/main/docs/screenshots/how-it-works.png)<br>How it works |  |

In-game captures from version 1.12.1 show the previous Odometer layout (Mage, level 6, class-colour accent).
</details>

## The window

**Lifetime Stats** (the default from 1.25) frames the window as a tome:
- **The frame:** a dark wooden frame with gold corners and a title plaque around clean parchment.
- **Navigation:** a menu of pages down the left, a search box, and dropdowns for the character (this one or all of them) and the time range.
- **The overview:** your character, four headline counters (kills, quests, achievement points, gold), a lifetime activity line, recent milestones from your Journal, highlights (your biggest hit, best boss DPS, best gold and quest days, longest kill streak) and recent activity, a page at a time.

**Stats Explorer** is the same frame with a dark wooden menu and a Session / Daily / Weekly / Monthly / Lifetime bar. Its overview shows:
- your lifetime score with its motto;
- recent activity as a timeline;
- a card each for Combat, Exploration, Progression and Collections, which open their pages;
- your pinned statistics along the bottom.

**Stone & Gold** is in the style of Altoholic: dark stone and steel with gold trim, a round portrait, chapters with gold headers in the menu and chapter tabs along the bottom. **Adventure Journal** is in the style of Dungeon Journal: dark brown leather in a darker frame with a thin gold line, a gold title and gold-edged buttons. Both are LifeTimeStats' own artwork and are not affiliated with those addons.

**Adventurer's Notebook** (the default from 1.21 to 1.24) turns the window into an adventurer's tome: a single hand-made sheet of aged parchment with torn edges and an inked frame. Six chapter tabs run down the side: **Hero** (Overview, Characters, Compare), **Deeds** (Travels, Battles, Deaths, Purse & Pack, Company), **Quests** (Adventures, Dungeon Tome, Life on the Road), **Legends** (Records, Feats & Firsts, Honours, Rolls of Note), **Chronicle** (Journal, Days) and **Lore** (How it works). The margin of each page lists that chapter's pages as tags, with Today below them. Each tab reopens the page you last read in it. Values are inked in your class colour. Every page has its own ink sketch in the margin (a compass on the Overview, a skull for Deaths, a backpack for Purse & Pack, crossed swords for Battles, and more). Earned achievements are stamped with a wax seal showing their tier, and a pinned Dashboard statistic is sealed once its goal is reached. The other skins (Stats Explorer, Stone & Gold, Adventure Journal, Adventurer's Notebook, Forever Journal, Odometer, Blizzard, ElvUI, Tukui, EllesmereUI) are in Settings; changing skin needs a /reload.


A Warcraft-style adventurer's journal (`/lts`) with gold trim, warm page panels, chapter accents and ledger counters. The accent colour can follow your **class colour**.

**Themes** (Settings → Theme, applies after /reload): **Auto** follows ElvUI, Tukui or EllesmereUI when available and uses **Forever Journal** otherwise. You can also select **Forever Journal**, **Odometer**, **Blizzard**, **ElvUI**, **Tukui** or **EllesmereUI** directly. Supported UI replacements supply live colours and fonts.

- **Header:** search box (Ctrl+F, also finds entries in the Top Lists, e.g. a spell or creature), Character / Account, Lifetime / Session / Today / Week / Month, settings, your portrait. In Account + Lifetime, hover a value to see each character's part.
- **Sidebar pages:** Dashboard, Travel, Combat, Deaths, Adventure, Wealth & Loot, Social & Silly, Records, Fastest & Uniques, Top Lists, Timeline, Adventurer's Life, Journal, Achievements, Compare, How it works. Keys 1–9, 0, F, A, C and H jump between pages while the mouse is over the window (never in combat, never while typing).
- **Statistic pages** pair headline counters with detailed tables and charts.
- Hover any row, counter or chart bar for exactly how it is measured and where a record came from.
- Ctrl + mouse wheel on the header changes the window scale. The default scale fits your screen height.

### Dashboard
Steps, jumps, kills and deaths counters · kills vs deaths in your five deadliest zones · net gold per day for 30 days · deaths by cause · quests/kills/deaths per level band · where your gold came from · jumps by hour of day · steps per day · crit rate, quest completion and dungeon runs with a boss kill · **Your legend**: signature spell, nemesis, most hunted creature, best fight and homeland.

Use **Manage pins** at the bottom of the Dashboard to search by statistic or category and pin up to four counters. Pins come first, and the original counters fill the remaining spaces. The same pins are available on each character, and their values follow the selected Character or Account scope and date range.

The **Layout** selector includes **Default**, **Exploration** and **Combat**. Choose a layout and press **Use** to apply its pins. Enter a name to **Save new**, or use an existing custom name to **Replace saved**. **Delete** removes a selected custom layout. You can keep up to twelve named custom layouts.

## What it counts (highlights)

| Page | Examples |
|---|---|
| Travel | Total distance; on foot, mounted, **swimming**, **flight paths** and as a ghost; steps; jumps; time in the air; flights; Hearthstone uses; mount-ups; shapeshifts; sits; auto-run toggles; time mounted, swimming, resting, indoors and outdoors; **most visited capital city, continent and zone**; zone changes; loading screens |
| Combat | Damage and healing done/taken; DPS; fights won; melee, spell, ranged and DoT hits; crits and crit rate; glancing blows; your attacks missed, **dodged, parried, blocked**, resisted, absorbed, evaded; attacks **you** dodged, parried, blocked, missed, resisted, reflected; crits and crushing blows taken; dodge rate; heals, crit heals, overhealing; killing blows; PvP kills; honorable kills; casts failed and interrupted; interrupts; dispels; buffs given and received; debuffs; duels; battlegrounds won and lost |
| Deaths | Deaths by cause (creatures, players, falling, drowning, fatigue, lava), while mounted/swimming/AFK, in dungeons and raids; spirit releases; corpse runs; resurrections offered/accepted/cast; time dead; falls survived; falling, drowning, lava and fatigue damage |
| Adventure | Quests accepted/completed/abandoned and completion rate; XP and XP per hour; levels; spells learned; talent points; skill-ups; reputation gained/lost; dungeon runs, runs with a boss kill, **dungeon bosses**; raid runs, **raid bosses**, full clears; world bosses; time in dungeons, raids, battlegrounds; gathering; fish; crafting |
| Wealth & Loot | Gold earned/spent and net per hour; looted, quests, vendors, repairs, flights, training, auction house, mail; vendor/bank/auction/mailbox visits; loot windows; items looted by quality; items destroyed; times your bags were full; gear changes; trades |
| Social & Silly | Chat, whispers (and whispers while AFK), emotes (dances, hugs, waves, laughs, cheers, bows, chickens, rude), /roll count, average and perfect rolls, inspects, assists, targets selected, NPC conversations, food, drink, bandages, AFK time, bags/character/spellbook/talents/quest log/friends/map opened, red error messages, screenshots, logins, reloads, and how often you opened this window |
| Records | Biggest hit, crit, heal, crit heal, hit and crit taken; most crits in a row; **biggest fall survived (damage and % of health) and biggest fatal fall; longest airtime, survived and fatal; longest corpse run by time and by distance**; longest wait for a resurrection; longest life between deaths; longest fight and most kills in one fight; kill streak; slowest quest and level; longest flight; most gold carried; fastest speed; longest session |
| Fastest & Uniques | **Fastest:** level-up, fight won, 10 kills, quest accept → turn-in, corpse run, flight, session start → first death, battleground win, and a fastest clear for every dungeon and raid. **Uniques:** NPCs met, vendors, trainers, flight masters, bankers, auctioneers, creature types killed, different players killed, dungeon/raid/world bosses, instances, zones, subzones, quests, items, spells, groupmates, duel opponents, emotes. **Firsts:** first kill, death, jump, quest, NPC, level-up, green, blue, epic, dungeon, boss, raid, player kill, duel won, battleground win, mount ride, fish |
| Top Lists | Dungeon book (every instance: bosses found / total, runs, clears, fastest), session history, battlegrounds won and lost, then top 100 of: creatures killed, players killed by class, killers, dungeon bosses, raid bosses, instance runs, zones by time/distance/kills/deaths, capital cities by time, continents by time/distance, instances by time, spells cast, time in each form, emotes, NPCs visited, reputation, skill-ups, time per level, red error messages, epic loot |
| Timeline | Today's counters, a 30-day chart (steps, kills, deaths, XP, gold, online time) and a day-by-day table |

Search finds any statistic by name across all pages.

### New observation statistics (1.13.0)

This release adds 222 statistics to the existing 616, plus Personal Best History, for 839 total dashboard entries:

- **Movement context:** sampled time, distance and longest/farthest intervals moving or stationary, on foot, mounted, swimming, in combat, solo or grouped, AFK or active, resting, indoors/outdoors, in the open world, dungeon, raid, battleground or arena, while falling, casting, channeling, and below 25% or at full health. Contexts overlap; do not add them together.
- **Corpse recovery:** actual ghost movement distance en route to your body, observed time moving and waiting, separate confirmed corpse retrievals and other resurrection methods, per-zone breakdowns, and fully observed run averages/records. Moving distance is not straight-line distance, and a retrieval button press alone does not count as success.
- **Window visits:** time with the vendor, bank, mailbox, auction house, trade, trainer, flight map, NPC conversation, quest dialog or book open; visit counts, completed-visit averages and longest visits.
- **Combat and pace:** sampled movement and fight records, known-outcome fight survival, and per-hour activity for kills, quests, gathering, crafting, loot, chats and more.
- **Rates and proportions:** recorded XP and gold breakdowns, healing/damage shares, and averages such as repair cost or XP per completed quest.
- **A living chronicle:** meaningful personal-best milestones can appear in your local Journal; the last-session recap can include its top new records. Both stay in-game and the journal option is configurable. The Top Lists page keeps a dated, bounded history of record changes.

All additions use the client's available observations; hidden or missing data is skipped rather than guessed. These counters begin with 1.13.0 and are not backfilled from older saves. See the [measurement details](https://github.com/SeanShaffer88/LifeTimeStats/blob/v1.13.0-forever/docs/expanded-statistics.md) for definitions, unknown-data handling and test limits.

## Achievements

111 achievements of LifeTimeStats' own, with up to 6 tiers each: **396 badges and 7,890 points**. Each one shows its tier pips, progress to the next tier and, on hover, every tier with the date you earned it.

| Category | Examples |
|---|---|
| Travel | Walk It Off (steps), Bunny Hopper (jumps), Frequent Flier (Unlicensed) (time in the air), Gryphon Miles, Fish Out of Water, Saddle Sore, Tourist, Off the Beaten Path, There's No Place Like Home, Identity Crisis |
| Combat | Slayer, Gladiator, Duelist, Critical Mass, On a Roll (crits in a row), Untouchable (dodges + parries), Wall, Heavy Hitter, Field Medic, Rude Interruption, Unstoppable, Warmonger |
| Deaths | Mortal, Gravity Always Wins, Forgot to Breathe, Stuck the Landing, Barely (fall survived at % health), Marathon Ghost (corpse run distance), Spirit Walker, Still Breathing |
| Adventure | Questor, Commitment Issues, Dungeoneer, Collector of Heads, Raider, Clean Sweep, Instance Regular, Growing Up, Patient Angler, Gatherer, Artisan, Well Regarded |
| Wealth | Earner, Big Spender, Dragon's Hoard, Fix It Again, Loot Goblin, Purple Rain, Junk Drawer, Hoarder's Dilemma |
| Silly | Critter Whisperer (/love critters), You Monster (critters killed), Dance Floor, Bawk Bawk, Free Hugs, Chatterbox, Gambler, Natural 100, Social Butterfly, NPC Whisperer, Not Enough Mana, Take a Seat, Brb, Where Am I?, Self-Aware |
| Fastest | Speed Leveler, Express Delivery, Rapid Fire, Back in a Flash, Blink and You Miss It (lower is better) |

Progress you already had when 1.3 was installed is awarded quietly and marked "before v1.3". **Alerts are off by default**: the sidebar shows "N new". Settings → Achievement alerts switches to a chat line, an on-screen toast (click it to open the page) or both.

## Adventurer's Life (key J)

Times drunk (tipsy, drunk, completely smashed) and sobered up · campfires lit and where · nights camped out vs at an inn · time in the wild and longest stretch without a town · inns and innkeepers · **unique hearthstones** and **different hearth locations** · flight paths found · books read · potions and elixirs · Well Fed, time eating and drinking · mounts and pets by name · times naked · breath held, fatigue · day vs night game time · days adventured.

## Journal (key L)

The Journal writes itself as you explore. Dated entries collect firsts, level-ups, new zones, first inn visits, boss kills, deaths, achievements and personal bests. Choose an entry type and optionally enter part of a zone name in **Zone**. The search ignores case. Leave **Zone** blank for all zones, including older entries without a known location. Browse matches with **Newer** and **Older**. Click an entry to read it or add, edit or remove a personal note of up to 500 characters. Notes stay in that character's local Journal and are included when you copy a full character backup. Chat shares, character sheets and stats-only backups exclude notes. **Life per level** compares what happened at each level, and **Travel log** lists each zone with its first-visit date and level.

Use **Chapters…** to create, rename or delete a named chapter. Open an entry to assign its chapter, then filter the Journal with **Chapter**. Deleting a chapter keeps its entries and notes. Up to forty named chapters are kept per character.

Write your own Journal entry with an optional chapter assignment. Manual entries use the character's current date, level and zone. You can edit or delete your retained manual entries. Automatic observations keep their original text. Entries support up to 500 characters and share the Journal's 600-entry history limit.

Chapters support an introduction and an epilogue of up to 500 characters each. Full character backups include both, along with manual entries and their existing notes and highlights.

Export the filtered Journal as **Text** or **Markdown** to copy it into your own document. Entries are ordered from oldest to newest. Exports include manual entry text. Private notes and chapter prose are off by default. Enable their separate option to include notes and the selected chapter's introduction and epilogue, and review the text before sharing it.

The Journal's **Search** field matches literal text in entries, personal notes and zones, alongside the existing filters. Mark an entry with **Highlight** to favorite it, then show only those highlights. Each chapter can have a private introduction and a summary of its retained entries, notes, highlights and places.

**Closing page** opens a local summary for the **Current session** or **Last saved** session. It collects observed places and bosses, new records, session totals and how many entries you annotated. Older sessions can show that earlier details were unavailable.

Compare two retained saved sessions to see totals and rates per saved play hour. The comparison uses each row's saved duration and identifies whether either row is still the current session.

## Adventure Guide (key G)

A Dungeon Journal-style compendium of everything your characters have seen. In **Account** scope it reads every character, and runs, bestiary entries and chronicle chapters are tagged with the character's name.

- **Suggestions**: dungeons in your level range you have never entered, bosses never killed, missing full clears and bosses that beat you.
- **Progress book**: every dungeon and raid as a chapter, with bosses seen (pulled), bosses killed and runs. Click a dungeon for its bosses.
- **Boss pages**: kills, pulls, wipes, kill rate, deaths in the fight, time fighting, fastest kill, first pull and first kill (with your level, item level and group), what killed you there and the loot you got.
- **Run history**: the last 200 dungeon and raid runs, with length, bosses, deaths, wipes, group size, who was with you, items looted and full clears.
- **Death codex**: deaths by boss fight, dungeon, zone (with the usual killer), killing ability and level.
- **Bestiary**: every creature you kill, with creature type, classification (elite and rare entries are highlighted), first zone, level range and first and last kill dates. It holds up to 3,000 creatures.
- **Zone atlas**: time, distance, quests, kills, deaths, items looted, new creatures, level-ups, visits and first and last visit for each zone.
- **Chronicle chapters**: your Journal grouped into ten-level chapters. Click one to copy it as text.
- **Group memories**: who you ran instances with, killed bosses with and who was there for your first kills.
- **Boss loot**: your own loot within 3 minutes of each boss kill. It is what you got, not a full loot table.

Boss rosters for the nine Forever dungeons and the Forever encounter IDs come from DBM-Dungeons' Forever encounter scaffolds (names and IDs only). In Krol'Dok Stronghold, Alcaz Island Prison, Blackmaw Hold and Shaper's Terrace it is not yet known which bosses are optional, so they are marked * and full clears are not counted there.

Everything here is also counted as statistics and top lists (boss wipes, kills by group size, boss loot by quality, kills by creature type and classification, deaths by hour and by level, and more). Tracking starts with 1.15.0, so nothing earlier is backfilled.

## Characters (key R)

Every character on this account in one place, kept on this computer only, laid out like the character select screen: a card for each character on the right (class crest, name in class colour, level, class and where you logged out), and the chosen character on the left, with your own 3D model (alts show their class crest, because the game does not give addons other characters' appearance), the key facts, and a table of professions, saved instances and lifetime highlights. **People** and **Farming** buttons under the cards switch the left side to those lists.

- **All characters**: level, class, gold, /played, item level and when you last played, with account totals.
- **One page per character**: race and class, title, guild and rank, gold, /played, rested XP, where you logged out, hearthstone, item level, bag space, best reputation, Adventurer score, professions with skill levels, and saved instances with time to reset. The page is refreshed every minute while you play that character.
- **People**: everyone who was in your group, with time grouped, how often they joined, first and last time, class and level. Account scope merges your characters.
- **Farming sessions**: your play sessions ranked by net gold per active hour, with XP, kills and the vendor value of your loot per hour.

New statistics: vendor value of your loot (by quality), the most valuable single loot, best gold, loot value, XP and kills per hour, and players grouped with.

### More on the Characters page (1.19)

Buttons under the character cards open:

- **Reputation**: every faction you have met, its standing and progress, and the date each standing from Friendly to Exalted was first reached. Reaching Friendly or better also writes a Journal line.
- **Currencies**: every currency per character, with the account total.
- **Item log**: every green-or-better item you got, newest first. Each entry has the time, zone, your level, its item level and where it came from: a boss (by name), a quest reward, a vendor, crafting, mail, a trade, the auction house, gathering, fishing or plain loot. It holds up to 1,000 items per character.
- **Gathering**: herbs, ore, skins and fish by zone, items gathered, and your best gathering sessions per hour.
- **Mail & trades**: who you mailed and traded with, and how much gold went each way.
- **Goals**: a target for any statistic, with a progress bar. `/lts goal steps 1000000` adds one, `/lts goal list` lists them, `/lts goal remove 2` removes one. Reaching a goal writes a Journal line and a chat line.
- **Trends**: this week against last week, and this month against last month, for steps, kills, deaths, quests, XP, gold, loot, time, damage, jumps, boss kills, gathering and fishing.

After a session of 10 minutes or more, a standalone journal recap opens four seconds after your next login. **Continue** closes it, and **Journal** opens the main journal. Tick **Never show again** to turn off the popup immediately. You can turn it back on in Settings → Chat and display → **Session window at login**. **Login recap in chat** controls the chat line separately. `/lts summary` shows the current session at any time.

### History (1.20)

More buttons on the Characters page:

- **Quest history**: every quest you turn in, with when, where, your level, the XP and gold it gave, and how long it took from accepting it.
- **Level history**: a snapshot at each level-up, with the time it took, gold, item level, base stats, zone, and your totals at that point.
- **Professions**: each skill's rank and how long 1-75, 75-150, 150-225 and 225-300 took. Each milestone also writes a Journal line.
- **Death map**: every death with its cause, place and map position. Deaths also show as skulls on the world map; hover one for details, and `/lts deathpins` turns them off.
- **Play habits**: time online by weekday and by hour.

Item tooltips say where you got an item, e.g. "Boss from Taragaman the Hungerer · Nov 15, 2026, level 14". The tooltip setting turns this off.

### Keeping your data safe (1.20)

- `/lts size` shows how big each character's saved data is and what takes the most space. You get a warning at login above 4 MB.
- A snapshot of your statistics is kept each day you play: up to three, with a combined 4 MiB text budget, stored in that character's own saved file. `/lts snapshot` lists them, `/lts snapshot show 2` gives the backup text, and `/lts snapshot restore 2` previews a merge; confirm to apply it.
- `/lts export items`, `quests`, `runs` and `deaths` export one log as CSV. Add `days 7` (for example, `/lts export quests days 7`) to copy only rows from the last seven days. The copy window shows the selected range and row count. Text starting like a spreadsheet formula is prefixed with an apostrophe so it is imported as text.
- A pinned Dashboard statistic that has a goal shows its progress ("Goal 45% of 1,000,000").

## Export everything

`/lts compendium` opens every statistic, fastest time, unique count, first and top list for every character, plus the account total, as CSV. Values are raw numbers: times in seconds, money in copper, distances in yards, firsts as Unix time. The Timeline page has a **Days / Months** switch; Months shows the last 12 months from the monthly totals.

On clients with the addon compartment (the addon list button by the minimap), LifeTimeStats is listed there: click to open, right-click for settings.

## Titles and character sheet

Achievements unlock titles ("the Barfly", "the Wanderer", "of Many Hearths", …). Pick one with `/lts title` or in settings; it shows by your name. `/lts sheet` (or **Sheet** in the footer) gives a copyable character sheet.

## Compare

The Compare page (key C) puts two of your characters side by side, or one character against all of them together. Every statistic, unique count, fastest time and your achievement points get a row with a lead bar; a **+** marks who leads (for fastest times, lower wins). Counters show how many stats each side leads. **Forget character** removes the data of an alt you deleted (asks first; never the character you are playing).

## Share

**Share** in the footer, or `/lts share`, previews a one-line summary of the page you are on, for example:

> [LifeTimeStats] Malikor: Died 143 times (17 from falling, 7 drowned), 52 corpse runs, longest 4m 10s; killed most by Defias Pillager

Edit it if you like, pick Say / Party / Raid / Guild / Instance, press Send. Nothing is posted until you do. `/lts share g deaths` posts straight to guild because you typed it. Topics: summary, travel, combat, deaths, adventure, wealth, social, records, fastest, achievements, timeline.

## Back up and restore

Open **Backup** or run `/lts export` and copy the text for safekeeping.

- **Stats only** is the default. It copies character statistics and personal-best history. **Restore** or `/lts import` accepts LTS1 and LTS2 backups and merges those records with your current data.
- **Full character** includes saved statistics, Journal entries and personal notes, level and travel history, and saved session history. Keep this text private if it contains personal notes. A full restore previews the snapshot and asks you to confirm replacing the saved record for the same character.

The full-character preview lists counter totals that will decrease and compares the current and backup counts of Journal entries, notes, saved sessions and named chapters. Review those differences before confirming the replacement. Named chapters and saved session closing details travel with a full-character backup.

Large backup pastes show checksum and entry-reading progress; full character backups also report character-data validation. Cancel or change the paste to stop pending reads without changing your stats. The merge preview still requires confirmation, and the final merge is applied in memory before WoW writes SavedVariables.

Large backup exports show progress while validating full-character data, encoding statistics or full-character data, and computing checksums. The initial copy of mutable values remains synchronous so the backup reflects one consistent point in time. Closing the dialog or switching formats cancels pending work. The export captures the character state when requested; later tracking changes do not alter that backup.

Choose **Account preferences** in the backup window to copy a separate preferences backup. It includes an allowlist of appearance and tracking options, not character data, window positions, or screenshot settings. Paste it into Restore to review the settings that would change, then confirm to apply them account-wide. Use `/reload` to apply appearance changes.

New account preference backups also include Dashboard pins, custom layouts and the selected layout. Older LTSP1 preference backups keep their original scalar-settings scope.

A confirmed full-character replacement first captures one local safety copy of the current character. Use the recovery control in Restore to preview that copy before applying it. Recovering it replaces the safety copy with the state being replaced, so you can reverse the recovery. Full-character backups also keep Journal highlights and chapter introductions.

Full character backups cover one character's saved record. Account settings, other characters, Dashboard pins, the active session, and in-progress tracking are outside that snapshot.

## Commands

| Command | What it does |
|---|---|
| `/lts` | Open or close the window |
| `/lts summary` | Print steps, jumps, kills, PvP kills, deaths and quests in chat |
| `/lts settings` | Open settings (also Options > AddOns > LifeTimeStats) |
| `/lts minimap` | Show or hide the minimap button |
| `/lts session` | Reset the session counters |
| `/lts share [s\|p\|r\|g\|i] [topic]` | Share a stat line (no channel = preview first) |
| `/lts compare` | Open the Compare page |
| `/lts export` | Open the character backup dialog |
| `/lts import` | Paste and restore a character backup |
| `/lts errors` | Recent Lua errors (Forever hides them), in a copyable window |
| `/lts dm` | What Forever's damage meter and death recap give addons, in a copyable window (for the developer) |
| `/lts sheet` | Copyable character sheet |
| `/lts title` | Cycle earned titles |
| `/lts recap` | One-line summary of this session |
| `/lts score` | Your Adventurer score and how it is made |
| `/lts csv` | Your play sessions as CSV, in a copyable window |
| `/lts debug` | Which game data sources work this session, in a copyable window |

`/lifetimestats` works too. Minimap button: left-click opens the window, right-click opens settings, drag to move.

## Settings

Options → AddOns → LifeTimeStats (or right-click the minimap button), in the addon's own theme:

- **Appearance:** theme (with colour swatches; Reload button appears when it changes), class colour accent, window scale, lock window, minimap button.
- **Chat and display:** session column, Login recap in chat, Session window at login, level-up line, kill counts on tooltips, milestones in chat, achievement alerts (Off / Chat / Toast / Both).
- **Screenshots:** on level-up, first boss kill, achievement (all off by default).
- **Tracking and title:** count pet damage, title picker.
- **Your data:** statistics, size and days of history; Backup, Restore, Character sheet, Reset session, Reset window, Erase character (asks first).

If the WoW UI canvas shrinks, the main window temporarily scales down to make room for the window and section tabs. It restores your preferred scale when space permits. Use **Reset window** in Options or `/lts resetwindow` if you need to recenter it. Switching between Normal and Fill screen still requires `/reload` to rebuild the layout.

## Good to know

- **Forever and the combat log.** Forever does not give addons the combat log. LifeTimeStats reads combat from experience and honor messages, the units you fight, the combat text feed and your own health instead. After each fight it also reads Forever's built-in damage meter: damage and healing you do (total and per spell), damage taken and who dealt it, avoidable damage ("stood in the fire"), damage to each enemy, pet damage, your share of group damage, boss damage, interrupts, dispels and overkill. Every fight not yet counted is read, oldest first. Death causes come from the game's death recap (fire, lava, falling, drowning, or the attacker and spell), else the meter's killing blow during a fight. Overhealing, buffs, debuffs and killing blows you deal still need the combat log and show **n/a**. Inside instances creature names are hidden, so those kills appear as "Unknown (instance)". `/lts debug` shows which sources are working.

- **Counting starts when you install it.** The game does not keep most of these numbers. /played and lifetime honorable kills come from the server.
- **Steps** = distance on foot ÷ 0.75 m stride. Travel and Cat form count as on foot.
- **Kills** count when something you or your pet damaged dies, so group kills count for each helper. Killing blows are separate.
- **Dungeon runs:** a /reload, disconnect or zoning out and back within 30 minutes stays the same run; an instance reset starts a new one. In the **Dungeon Book**, fastest clear measures entry to the final required boss in a complete roster. The book labels incomplete rosters and tracks discoveries while withholding new clear, completion and fastest-clear awards. The highest Dungeon Crawler, Brave New World and Bestiary Complete tiers depend on verified rosters. Previously recorded clears and earned achievements stay in your history.
- **Falls:** "survived" means you were still alive 1.5 s after the fall damage. Airtime is measured from leaving the ground to landing.
- **Corpse runs** go from releasing your spirit to getting your body back (or using the spirit healer).
- **Session** is since you logged in; a /reload keeps it. **Today** resets at local midnight. 40 days of daily history are kept for the charts.
- **Your data is stored twice** (account and per-character SavedVariables). If both current copies are rejected, the addon tries a separate previous generation from the character file. It keeps that generation only for records within its recovery budget. These copies are not disk transactions: WoW controls when SavedVariables are written, and if the character file cannot load, its earlier generation is unavailable. Keep manual backups for recovery outside those files. A stats-only restore merges records and keeps the newest 200 personal bests. See [Back up and restore](#back-up-and-restore) for the full character option.
- The **How it works** page in the window explains every measurement.
- The **Journal** records new personal bests as local adventure moments by default; turn this off under Settings → Chat and display. No new record is sent to another player.
- Unique lists stop growing at 20,000 entries each; tally buckets track up to 400 distinct labels in normal play (existing labels continue counting; new labels may be omitted at the limit; aggregate counters are separate); daily history keeps 40 days, and older days are kept as monthly totals.
- Nothing is ever sent anywhere unless you press Send in the Share dialog or type `/lts share` with a channel. No chat spam unless you turn on milestones.
- Loot, duel, roll, reputation and skill messages are read with the client's own text, so other languages should work (only English has been tested for live tracking). Selected backup controls, progress messages, Options labels, and main view selectors have a German translation; untranslated text falls back to English.

## Files

```
LifeTimeStats/
  LifeTimeStats.toc
  Core.lua  Themes.lua  Stats.lua  Widgets.lua  Trackers.lua  Extras.lua  Fallback.lua  Life.lua  Story.lua
  Meter.lua  Chronicle.lua  Dungeons.lua  Guide.lua  Roster.lua  Collections.lua  Goals.lua  Upkeep.lua  History.lua  Character.lua  Social.lua  Achievements.lua  Share.lua  Backup.lua
  Notebook.lua  UI.lua  GuideUI.lua  RosterUI.lua  CollectionsUI.lua  HistoryUI.lua  Options.lua  Expanded.lua
  Media/icon.tga  Media/dot.tga  Media/icons/*.tga  Media/notebook/*.tga  Media/notebook/sketches/*.tga  icon.png  logo.png
  README.md  CHANGELOG.md  DESCRIPTION.md  AUDIT.md  CREDITS.md  LICENSE
```

## Support
Found a bug or have an idea? Open an issue: https://github.com/SeanShaffer88/LifeTimeStats/issues
Include the output of `/lts debug` and `/lts errors` (both open in a copyable window).

### Release validation matrix

| Target | Locale | Artifact | Validation |
|---|---|---|---|
| Forever 1.60.1 / Interface 16001 | English UI and tracking baseline | GitHub `-forever.zip` | CI verifies archive contents and initializes packaged Lua against a stub harness. Record the exact client build and live results separately. |
| Same client | Non-English clients | Same ZIP | Some tracking paths use localized client strings; full coverage has not been verified. |
| Other clients / external packaging | — | — | Retail and other Classic clients are unsupported. `.pkgmeta` is not the authoritative GitHub release recipe. |

Before publishing, test the candidate ZIP in Forever: clean install without optional addons, upgrade on a copy of existing saves, `/reload` and logout recovery, restricted combat tracking, backup preview/restore, all skins at different UI scales, and large-data refresh/restore behavior. Record the build, locale, artifact checksum and any unverified cases. Stub timing does not establish in-client frame latency. To check the API report against a specific capture, run `python scripts/api_scan.py <dump.json> --expect-client "<exact client label>"`. The scanner compares declarations, not runtime availability or behavior.

</details>

<details>
<summary>Build, tests and automation</summary>

## Development
- `tests/run.py` runs every Lua file under Lua 5.1 with a stubbed WoW API (needs Python and `pip install lupa`): `python tests/run.py`.
- `tests/expanded.py` tests the new observation counters, hidden/missing APIs, edge cases and formatting under the same Lua 5.1 stub harness: `python tests/expanded.py`.
- `tests/package_release.py` validates the versioned ZIP layout, manifest, required assets and SHA-256 sidecar.
- New record history is saved locally, bounded to the 200 most recent breakthroughs per character/session, and included in text backups. Per-sample interval records need a meaningful gain before they create history or Journal entries.
- These stubbed tests are not a live in-game compatibility test. `docs/screenshots/` holds the README images; `tests/`, `docs/` and `scripts/` are left out of release zips.

### Measurement and retained data

Statistic detail cards, value tooltips and Compendium CSV measurement rows share the measurement resolver. They separate the current feed's availability from historical totals, describe sampled or derived values, and show the provenance start and retained window. Unsupported numeric exports are empty; a supported zero remains numeric. Account results are conservative when characters have different coverage. Session metadata belongs to the active character.

Schema 3 records bounded source-family transitions from this version onward (eight per family). Earlier source history remains unknown; opening an inactive character does not invent an observation start. Full-character backups validate and preserve provenance and omission flags. Legacy statistics imports retain existing omission evidence. Future save schemas are refused.

Unique sets admit at most 20,000 identities and tallies 400 labels. Once an admission is omitted, unique counts read “at least” and top lists describe retained labels. Existing oversized legacy sets remain intact. Daily details retain 40 days with earlier aggregate totals folded into months; sessions retain 300 rows, personal-best history 200, Journal 600, runs 200, items/quests 1,000 and deaths 500. `/lts size` reports counts, limits and retained date windows. “Best retained day” refers to available daily details rather than an all-time daily record.

One initialized sampling dispatcher coordinates periodic observers. It keeps guarded lightweight fall and taxi-state probes in its existing frame entry so short falls and flight endpoints keep their original timing fidelity; heavier health/airtime work is inactive while grounded. This reduces frame callbacks, not idle CPU to zero. World leave/logout and unreadable fall state reset armed observers. Host mock timing and callback measurements do not establish in-game CPU or frame latency.

`tests/measurement.py` checks reviewed coverage of all 992 advertised definitions, availability, legacy/account metadata, bounded backup validation and retention. `tests/sampling.py` checks dispatcher lifecycle, failure isolation, short falls and bounded gaps. Both run in the release workflow.

### Check game API compatibility from the command line

Run `python scripts/api_scan.py /path/to/forever_api.json --json` against an
existing Forever API snapshot. The report lists possible missing calls and the
files where they appear. It reads Lua source without running it and doesn't
change the game or its saved data. A reported call isn't necessarily a bug:
the check can't tell whether the addon has a fallback.

Run `python -B scripts/package_release.py --tag vX.Y.Z-forever --plan-json`
to validate the release version and preview the archive file list without
writing to disk. Replace `X.Y.Z` with the current addon version.

</details>

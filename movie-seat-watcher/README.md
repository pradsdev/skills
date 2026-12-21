# Seat Scout (India)

**You pick the movie. Seat Scout helps you find your seats.**

The group has finally agreed on a film. Now you're opening show after show, looking for seats together, checking another cinema, and trying to remember which screen had the pair you liked.

Tell Seat Scout what you're looking for instead. Two seats near the centre for a weekend film. A row together for the family. An IMAX show at your favourite cinema.

Seat Scout is a [Hermes Agent](https://hermes-agent.nousresearch.com/docs) skill that checks District showtimes and the seat maps for candidate shows, then brings the matching options back into the conversation. You choose where to sit and book the tickets yourself.

![Movie seat finder for Hermes Agent and District MCP](assets/movie-seat-watcher.png)

[Try it](#try-one-check) · [Install](#get-started) · [Setup guide](references/setup.md) · [Troubleshooting](#troubleshooting)

**India only:** District currently operates in India. Seat Scout covers cinemas in India available through District; individual city, cinema, and seat-map coverage depends on the connection.

## Make it your kind of movie night

A good seat means something different to everyone. You might want a pair near the centre, enough seats for your friends to sit together, or a particular format at a cinema you already love.

Give Seat Scout your movie, cinemas, dates, party size, and seating preferences. It checks the requested shows for a match, including the layout of each recommended session. Consecutive seat numbers alone don't prove that everyone will be sitting together across an aisle.

You get a shortlist to choose from instead of another set of seat maps to compare. If the connection can't verify the seats, Seat Scout says so.

## Try one check

After installing the skill and connecting District, ask Hermes:

```text
Use movie-seat-watcher.
Find 2 adjacent seats near the centre for Interstellar (English)
at PVR Vega City in Bengaluru tomorrow. Use Asia/Kolkata time.
Check once; don't book or schedule anything.
```

Replace the movie and cinema with ones you want to check. This is an example request, not a claim that the film is currently showing. There's also an optional [Bengaluru cinema list](examples/bengaluru.md); it is never selected automatically.

### What comes back

A compact shortlist grouped by local date and cinema, with showtimes, format and language, exact seat labels when verified, and the prices returned by District. Each result includes a check timestamp and any limits on the search.

Seat Scout checks each recommended session's own map. If exact availability or physical adjacency can't be confirmed, the answer says **seat match unknown**. It also reports `No qualifying seats`, `No show found`, or `MCP error` rather than quietly leaving a requested cinema out.

Seat availability can change before you book. A recommendation doesn't reserve anything.

## Get started

You'll need:

- **Hermes Agent**, configured with a model and tool access.
- **Your own working official District MCP connection**, with read-only movie discovery and showtimes. Exact-seat recommendations also require a read-only seat map for the selected session.
- Your movie-night preferences. Hermes asks for missing details; your personal settings aren't bundled here.

> **Check District access first.** District's published OAuth callback allowlist does not currently list Hermes, so a direct sign-in may be blocked. District also limits its connector to personal use/testing and currently disallows third-party apps built on it. This is an independent instruction skill, not a hosted service or provider approval. Read the [setup guide and official restrictions](references/setup.md) before relying on a new connection.

### Install in Hermes

```bash
hermes skills install pradsdev/skills/movie-seat-watcher
```

Review the security scan and confirm. If you've customized a skill with the same name, back it up before replacing it. Installation connects no accounts, starts no monitoring, and books nothing.

Seat Scout is the public-facing name. The installation identifier remains `movie-seat-watcher`. This skill lives in the shared `pradsdev/skills` collection; the earlier standalone repository remains available for existing installations.

### Alternative: Skills CLI

If you use the [open Skills CLI](https://github.com/vercel-labs/skills), you can install the package with:

```bash
npx skills add pradsdev/skills --skill movie-seat-watcher --agent hermes-agent
```

Requires Node.js/npm; follow the CLI's current prerequisites and interactive scope prompts. Choose one installation method, not both. For a profile-specific Hermes setup, prefer the native Hermes command above. The Skills CLI supports a Hermes target, but installing the instructions does not configure District, a scheduler, or notifications, and does not establish compatibility with other agents.

## Find the seats that suit you

Describe where you'd like to sit in your own words. Ask for seats together, a relative centre preference, a particular format, or accessibility requirements. Row letters vary between auditoriums, so "near the horizontal centre" is more portable than assuming row J is always central. Restricted seats must not be recommended without eligibility.

Seat Scout covers the dates and cinemas you request. If there are too many sessions to check, Hermes asks you to narrow the scope or identifies the unchecked sessions instead of claiming a complete search.

## Optional: let Seat Scout keep an eye out

Sometimes the show you want isn't listed yet, or the right seats aren't available when you check. You can explicitly ask Seat Scout to watch for a new match for a limited period.

You choose the check frequency, timezone, end time or duration, and notification destination. Hermes confirms the exact schedule and expected model/MCP usage before starting. Monitoring needs a working scheduler and delivery channel; the skill does not provision them.

Monitoring uses only a preconfigured managed scheduler with host-enforced permissions. Seat Scout must not edit OS cron or services, start background shell processes, install a scheduler, or weaken approvals. Scheduled checks require a restricted read-only toolset, an approved notification destination, and a scheduler-enforced stop. If the host can't enforce those controls, Seat Scout offers a one-time check instead. See the [monitoring security checklist](references/setup.md#monitoring-security-checklist).

One-time checks always return a result. They never authorize later checks.

Scheduled checks alert only when a new eligible show or a material seat/price change newly matches your criteria. Unchanged results stay quiet; operational failures are reported distinctly. Duplicate alerts are suppressed, and watches stop at the agreed endpoint or on cancellation. No default polling schedule is included.

## You choose. You book.

Seat Scout uses read-only District data. It never holds seats, books tickets, makes payments, cancels bookings, or edits accounts. It doesn't scrape cinema websites or bypass access controls to fill gaps in the connection.

The skill never requests passwords or OTPs or starts a login. Connection setup belongs in your client's supported flow, outside a seat check.

**Instructions, not a sandbox:** these rules guide the agent; they are not provider-side permission restrictions. Keep runtime approvals enabled and restrict tools where your client supports it.

The [Snyk audit](https://skills.sh/pradsdev/security/snyk) has flagged persistent scheduling as a system-service-change capability (`W013`). This package narrows that capability to approved managed jobs; it doesn't install system services. An external audit may still flag scheduling even with these safeguards. Static package tests check the written rules, not whether a particular host enforces them.

This project is for personal use, not a booking product. It is not affiliated with or endorsed by District or PVR.

## Troubleshooting

| Problem | What to check |
| --- | --- |
| Skill installed, but no District tools | Installation adds instructions only. Follow the [setup guide](references/setup.md) and verify connection/tool discovery separately. |
| Sign-in fails or callback is rejected | Check District's current allowed callbacks. Hermes is not currently listed; ask District about supported access rather than retrying or bypassing it. |
| Showtimes work, exact seats don't | Your connection must expose a read-only map for that exact session. Without it, seat matching stays unknown. |
| No matching film or cinema | Confirm title, language, city, date, and venue. An unresolved title isn't evidence that bookings haven't opened. |
| No alerts arrive | A one-time check creates no watch. Explicit monitoring also needs a confirmed finite schedule and configured delivery. |

## Bring Seat Scout to your next movie plan

[Install it in Hermes](#get-started), connect District through a supported setup, and ask for the seats you'd like. If you're usually the one who sorts out the tickets, share the repo with the rest of the group too.

For questions, [open an issue](https://github.com/pradsdev/skills/issues) with your Hermes version, the request you tried, and a redacted error. Don't include credentials, OTPs, phone numbers, booking details, or private seat-watch state. For District access or service policy, use the contact options in its [official documentation](https://github.com/Eternal-District/mcp-server-manifest).

[Read the skill](SKILL.md) · [View on skills.sh](https://skills.sh/pradsdev/skills/movie-seat-watcher) · [MIT license](LICENSE)

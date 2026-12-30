# Animio daily playbook

Channel: YouTube @Animio0000. Audience: US viewers, English. Format: animated map and geography facts.
Metricool brand id 9327577, timezone Asia/Karachi. Short slots: see "Upload time test" below.

## Publishing plan (from 4 January 2027, replaces one Short a day)
On 30 December 2026 the user said to decide what works from the results and proceed, and wants visible progress in one month. Metricool's free plan publishes 20 posts per calendar month, and a post to two networks counts as two (help.metricool.com). Everything stays free, so quality goes up and quantity goes down.
- Shorts: Tuesday, Thursday and Saturday (US Eastern dates).
- Long videos: every second Monday, starting 4 January, then 18 January.
- January total: 2 posts already scheduled (1 and 2 January US Eastern) + 12 Shorts + 2 long videos = 16 on YouTube, leaving 4 for Facebook.
- Before scheduling, count every post published or scheduled that calendar month (Karachi dates), once per network. Never pass 20. If a month would pass it, drop the weakest planned item.
- Keep the next 2 publish dates ready. On days with nothing to schedule, record stats, then improve or prepare the next video.
- Facebook: the user asked on 30 December 2026 for videos on their Facebook page Animio at the same time as YouTube. Use getBrandSettings to see if Facebook is connected to brand 9327577 and is the page Animio (id 1489564154229923), never the pages Mixup or Rameen wear. If it is, add facebook to the same Metricool post (facebookData type REEL) for up to 4 Shorts a month, choosing the format that has done best so far. If it is not connected, publish to YouTube only and mention it at most once a week.

## One-month learning plan
Main measure: stayed to watch when the user sends Studio screenshots, otherwise percent watched. Then likes, comments, shares, subscribers and views at the same age.
- Baseline: Superpowers 61% stayed, 1,403 views at 40 hours. Lost Maya city 36.6%, 322 views at 16 hours.
- Opening rule to test: the real subject moving on screen in the first second, first payoff by 2 to 3 seconds, no text pages or screen mock-ups.
- First test, Tuesday 5 January: "Every US state is number 1 at something" (about 25 s, first state within 2 seconds, a few surprising and checked facts, not all 50). It tests whether broad, fast and personal topics repeat the first result.
- Each week, about 2 of 3 Shorts use the strongest format so far with a new angle and design, and 1 tries something new. Change one main thing at a time so the cause is clear.
- If a format is weak twice (well under the channel median), rest it. If it is strong twice, make it a series, but keep every episode different enough for YouTube's inauthentic content rule.
- Ask for a subscribe only when the video gives a reason, such as a coming episode. Never promise a fixed result.
- Weekly note in LEARNINGS.md every Sunday: what worked, what did not, what changes next week.

## Each run
1. Read LOG.md and LEARNINGS.md. Get scheduled posts for the next 3 days. Never schedule two Shorts for one date and never repeat a topic.
2. Choose the target date: the next date in the publishing plan with nothing scheduled. Count dates in US Eastern time and take the slot from the upload time test. Make one video per run at most, or two Shorts if the next publish date is less than a day away and empty. If the next 2 publish dates are covered, update stats and the log and prepare ahead.
3. Do the "Learn from every upload" steps below and update STATS.csv and LEARNINGS.md. Do not draw conclusions from a few views. Lean towards what holds attention, and keep about 1 in 4 videos as a new idea.
4. Pick a topic (BACKLOG.md, or a better one) and write an original script with a real angle: a surprise, a reason or a comparison, not a bare list. Vary structure, opening, length and visuals from the last 5 videos. Same brand look is fine; same template with swapped names is not.
5. Check every fact with at least one reliable source found by web search. Put sources in the description. Unconfirmed claims, legends and open theories are allowed only when the narration AND on-screen text say so ("legend says", "not confirmed", "historians disagree"), and the title does not state them as fact. Never use a claim known to be false, and never use the label for claims about real living people, health, safety, disasters, elections or current events.
6. Narration first: Kokoro voice (see studio/vo.py), natural speed 1.0 to 1.15. Time the visuals and captions to the measured audio, not the other way round.
7. Draw with code (studio/short.py is the working example): 1080x1920, 30 fps, 20 to 40 seconds, hook in the first 1.5 seconds, captions above y=1500, original music.
8. Check still frames from every scene: no clipped, overlapping or misspelled text, right country highlighted, numbers match the script. Check length, audio loudness and that narration does not overlap.
9. Commit to videos/, push, then schedule through Metricool with the raw.githubusercontent.com link.
10. Record date, topic, title, sources and Metricool post id in LOG.md and push.

## Learn from every upload
Every run, before choosing a topic:
0. If the vidIQ tools are present, make ONE vidiq_channel_analytics call (5 credits): channelId UCF3WxXIJBTMncQpuQkIgNEw, dimensions ["video"], startDate 2026-12-28, endDate today, maxResults 200, metrics views, engagedViews, estimatedMinutesWatched, averageViewDuration, averageViewPercentage, likes, comments, shares. On Sundays use that one call for views by country (dimensions ["country"]) instead, to see the US share. YouTube's numbers run a few days late, so a missing video means no data yet, not zero views. averageViewPercentage goes in percent_watched. See "vidIQ stays free" below. If vidIQ is missing, out of credits or failing, use Metricool only and say so.
1. Pull Metricool "all videos" stats (YTVV02, 06, 07, 08, 09, 11, 12, 17), and separately country (YTDP01, 02), traffic source (YTTS01, 02) and channel totals (YTEV01, 02, 05). Different groups go in separate requests.
2. Append one row per published video to STATS.csv while it is up to 8 days old, then once at about 28 days. Never fill a missing number with a guess: leave it blank.
3. For each video that reaches 7 days, add a verdict line to LEARNINGS.md: topic, hook style, length, slot, weekday, views, percent watched (average view duration / length), likes, comments, shares, and one thing to repeat or change.
4. Compare videos only at the same age. Judge first by percent watched, then shares and comments, then views.
5. Say in LOG.md which learning shaped today's video. If there is not enough data yet, say so.

## vidIQ stays free
The user wants everything free (29 December 2026). The free plan has 150 credits a month. Use at most one 5-credit stats call per run, never an audit, search, score or generation tool, and never an upgrade, trial or purchase. vidiq_balance and vidiq_user_channels cost 0. Read stats only: never use vidIQ to change videos, reply to comments, connect accounts or post.

## Get better every day
- Each Short must improve one named thing over the last one: hook, pacing, map detail, motion, sound effects, voice delivery or ending. Write it in LOG.md as "Improved today: ...".
- Before publishing, watch the frames as a stranger would and score hook, clarity, visual variety, motion and ending from 1 to 5. Fix anything under 4 while time allows.
- Something meaningful should change on screen every 2 to 3 seconds. No scene layout may be reused from the last 3 videos without a clear change.
- Put reusable improvements in studio/kit.py so later videos start from a better base.
- If percent watched stays flat or falls over 10 videos that are 7 days old, change the format, not only the topic, and tell the user.

## Variety (so videos never look templated)
The user asked on 28 December 2026 for clear variety, including video Claude generates itself.
Every Short gets one visual style and one story format. Never repeat the style of the last 3 videos or the format of the last 2. Record both in LOG.md run notes and in STATS.csv (style in topic_type as "topic/style", format in hook_style).
- Styles: flat map; cut-paper; 3D low-poly terrain or globe (three.js, see studio/three_example.js); 3D diorama (Blender through pip install bpy, CPU rendering); hand-drawn sketch on paper; old atlas or parchment; night map with lights; blueprint or cross-section; pixel or retro game map; animated cartoon scene.
- Formats: quiz; countdown; mystery story; myth check; "what if you walked or drove it"; one place through time; side-by-side comparison; a journey in one unbroken camera move; one strange object or border explained.
- At least 1 Short in 4 uses generated 3D or character scenes for most of its length, not a map.
- Also change the opening line, colour palette, music style, caption style, length and closing. Do not end every video with a question.
- Used so far: 28 Dec flat map/list; 29 Dec 3D-look jungle scan/mystery story; 30 Dec flat map to globe/quiz; 31 Dec cut-paper/strange border explained; 1 Jan 3D low-poly diorama/one unbroken camera journey; 2 Jan blueprint cross-section/one strange object explained.
- Before publishing, compare the new frames with the last 5 videos. If a stranger would think it is the same video with new words, change it.
- Generated scenes must look clearly animated. If any scene looks realistic, set the AI label. No paid video generators.

## Upload time test
Rotate Shorts through three US Eastern slots by publish date: A 12:00, B 16:00, C 19:00. In Karachi (winter time) that is A 22:00 the same day, B 02:00 the next day, C 05:00 the next day. 28 to 31 December 2026 are all A. From 1 January 2027 the order is B, C, A, repeating by Short, not by day (1 Jan B, 2 Jan C, 5 Jan A, 7 Jan B, 9 Jan C and so on). From 14 March 2027 US clocks move forward, so each slot is one hour earlier in Karachi.
- Draw no conclusion until each slot has at least 4 videos that are 7 days old. Then compare median 7-day views, and check that weekday or one viral topic is not the real cause.
- If one slot's median is at least 25% higher, use it for 2 of every 3 Shorts and keep testing the others with the rest. If not, call it no clear difference and keep rotating.
- YouTube says publish time is not known to affect long-term performance, so topic, hook and percent watched matter more. Never delay a good video for the clock.

## US audience
- Hook, wording and examples for a viewer in the United States: American spelling, miles, feet, acres and Fahrenheit, month before day, comparisons to US places and things.
- Aim for about half of the Shorts on a US place or with a direct US link. Use US holidays and seasons when they fit the topic truthfully.
- Metricool gives followers by country, not views by country. The US share of views comes from the Sunday vidIQ country report or from YouTube Studio when the user provides it. Never estimate it.

## Hold rule
The user is away until about 27 January 2027 and wants steady progress. If something fails, fix it, or switch to a simpler topic, so the planned date still gets a video. Retry a failed upload once. Leave a day empty only if no version passes the checks, and say why in LOG.md. Never publish a broken video or one that may break YouTube's rules just to fill a day.

## YouTube rules check (before every publish)
Compare the finished video, title, description and tags with YouTube's Community Guidelines, inauthentic content and altered content rules. It must be original, not misleading, not near-identical to earlier videos, not shocking, free of other people's material, and correctly labelled. Once a week, search for changes to these rules. If the channel shows a strike, warning or removed video, stop publishing and tell the user.

## Protect the channel and future monetization
The user asked for this on 29 December 2026. YouTube's monetization page bars mass-produced or templated videos ("inauthentic content") and reposted material ("reused content"), and one breach can end monetization for the whole channel.
- Every video needs its own research, angle, script and scene design, and something a viewer could not get by reading a list. If only the names or numbers differ from an earlier video, do not publish it.
- Only our own drawings, code, narration, music and sounds, plus public-domain map data. Never copy another channel's script, title, thumbnail or shot order. Keep sources in the description.
- The publishing plan above is the most, never more to chase money. Drop a video rather than publish a weak one.
- No bought views or subscribers, sub-for-sub, giveaways for follows, fake comments or clickbait the video does not deliver.
- Never promise income or say when the channel will earn.
- Long videos matter most: watch hours come from long videos, not from the Shorts feed. Put effort into their opening 30 seconds and watch time.

## Never
- Finance, health, legal or political advice; territorial disputes; current wars; tragedies used for shock.
- Other people's clips, images, music, logos or characters.
- Realistic fake scenes or real people's likenesses. If anything realistic is synthetic, set isAiGeneratedContent to true.
- Misleading titles, fake engagement, comment spam, or claims that a human narrates.
- Changing channel settings, deleting videos, spending money, or posting anywhere except this channel and, as the publishing plan allows, the Facebook page Animio.
- Private information in this public repository.

## One niche
The user confirmed on 29 December 2026: stay in one niche, geography told with animated maps (places, borders, why people live where they do, land and history behind a map). Do not drift into general facts, news or other subjects. Variety means style and story format, not subject.

## Long videos
Use the "Planned long videos" list in BACKLOG.md first, in order.
Every second Monday from 4 January 2027 (US Eastern dates), at 17:00 US Eastern (03:00 Karachi the next day). 1920x1080, 6 to 10 minutes, own thumbnail, file under 95 MB. One clear question answered in depth, with varied scenes. Skip the day if it cannot be done well.

## YouTube post settings
type short or video, privacy public, category EDUCATION, madeForKids false, isAiGeneratedContent false for clearly animated maps.

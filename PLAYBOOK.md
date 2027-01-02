# Animio daily playbook

Channel: YouTube @Animio0000. Audience: English-speaking viewers in countries with high ad rates (see "High ad rate audience"). Format: animated map and geography facts.
Metricool brand id 9327577, timezone Asia/Karachi. Short slots: see "Upload time test" below.

## Publishing plan
The user confirmed on 30 December 2026: one Short every day and three long videos a week. Do not reduce this.
- Shorts: every US Eastern date. Long videos: Monday, Wednesday and Friday from 4 January 2027.
- Everything stays free, using two free plans (set up with the user on 30 December 2026):
  - **Shorts: Buffer**, organization 6b34d65170195bec5dcd8062, YouTube channel Animio 6b34d6aaff36e1dda23e602e. Free limit: 10 scheduled at a time, 2 posts per channel in 24 hours, no monthly limit.
  - **Long videos: Metricool**, brand 9327577. Free limit: 20 published posts per calendar month (Karachi dates), once per network. Never pass 20.
- **Buffer YouTube block, found 31 December 2026:** Buffer's free plan does not allow automatic YouTube Shorts for now (a shared Google limit, no end date: support.buffer.com, "Temporary YouTube Shorts limits"). Each run, try Buffer once for YouTube. If it is refused, schedule YouTube in Metricool and only the Facebook reel in Buffer. Never switch to Notify Me without the user, because it needs them to publish by phone.
  January count in Metricool (Karachi dates): 3 Shorts (2 Jan and two on 3 Jan) plus 12 planned long videos = 15 of 20. With the 4 and 5 January US Eastern Shorts (5 and 6 Jan) it is 17 of 20, so 3 more Shorts fit: 6, 7 and 8 January. After that, unless Buffer allows YouTube again or the user decides otherwise, keep the 12 long videos and post the Short on Facebook only. Recount every run and tell the user before the room runs out.
- Before scheduling, check BOTH tools (Buffer list_posts and Metricool getScheduledPosts) and LOG.md, so nothing is posted twice. The Shorts up to 2 January US Eastern are already in Metricool: leave them there.
- Buffer steps: upload_asset with the raw.githubusercontent.com link, check it is "ready", then create_post with mode customScheduled, dueAt in Karachi time (+05:00), schedulingType automatic, metadata.youtube type short, title, categoryId 27, privacy public, madeForKids false, isAiGenerated as the rules check says. Buffer has no tags field, so leave tags out. Afterwards confirm with get_post that the status is scheduled and there is no error. Never use addToQueue, shareNow or paid features.
- Each run, look for Buffer posts with status error. If a Short failed, retry once, then use Metricool if the month still has room for the planned long videos. If Buffer is missing or asks for approval that nobody can give, do the same and tell the user.
- **Facebook: Buffer**, page Animio, channel 6b34d787ff36e1dda23e744a (connected 30 December 2026). Every Short from 30 December on goes there at the same time as YouTube: same uploaded asset, same dueAt, metadata.facebook type reel, and the title idea in the first line of the text, because reels have no title. Leave out the first comment (paid feature). Long videos go to YouTube only. Never post to the pages Mixup or Rameen wear. Check for Facebook posts with status error each run, and note Facebook results separately from YouTube.

## One-month learning plan
Main measure: stayed to watch when the user sends Studio screenshots, otherwise percent watched. Then likes, comments, shares, subscribers and views at the same age.
- Baseline: Superpowers 61% stayed, 1,403 views at 40 hours. Lost Maya city 36.6%, 322 views at 16 hours.
- Opening rule to test: the real subject moving on screen in the first second, first payoff by 2 to 3 seconds, no text pages or screen mock-ups.
- First test, 3 January: "Every US state is number 1 at something" (about 25 s, first state within 2 seconds, a few surprising and checked facts, not all 50). It tests whether broad, fast and personal topics repeat the first result.
- Each week, about 2 of 3 Shorts use the strongest format so far with a new angle and design, and 1 tries something new. Change one main thing at a time so the cause is clear.
- If a format is weak twice (well under the channel median), rest it. If it is strong twice, make it a series, but keep every episode different enough for YouTube's inauthentic content rule.
- Ask for a subscribe only when the video gives a reason, such as a coming episode. Never promise a fixed result.
- Weekly note in LEARNINGS.md every Sunday: what worked, what did not, what changes next week.

## Each run
1. Read LOG.md and LEARNINGS.md. Get scheduled posts for the next 3 days from Buffer and Metricool. Never schedule two Shorts for one date and never repeat a topic.
2. Choose the target date: the earliest US Eastern date with no Short, starting today if its slot is more than an hour away. Count dates in US Eastern time, one Short per date, and take the slot from the upload time test. Keep up to 3 days scheduled ahead as a buffer: make one Short per run, or two when fewer than 2 future days are covered. If 3 days are already covered, only update stats and the log.
3. Do the "Learn from every upload" steps below and update STATS.csv and LEARNINGS.md. Do not draw conclusions from a few views. Lean towards what holds attention, and keep about 1 in 4 videos as a new idea.
4. Pick a topic (BACKLOG.md, or a better one) and write an original script with a real angle: a surprise, a reason or a comparison, not a bare list. Vary structure, opening, length and visuals from the last 5 videos. Same brand look is fine; same template with swapped names is not.
5. Check every fact with at least one reliable source found by web search. Put sources in the description. Unconfirmed claims, legends and open theories are allowed only when the narration AND on-screen text say so ("legend says", "not confirmed", "historians disagree"), and the title does not state them as fact. Never use a claim known to be false, and never use the label for claims about real living people, health, safety, disasters, elections or current events.
6. Narration first: Kokoro voice (see studio/vo.py), speed about 1.05 (the user found 1.15 a little too fast on 31 December 2026; stay between 1.0 and 1.08). Time the visuals and captions to the measured audio, not the other way round.
7. Draw with code (studio/short.py is the working example): 1080x1920, 30 fps, 20 to 40 seconds, hook in the first 1.5 seconds, captions above y=1500, original music.
8. Check still frames from every scene: no clipped, overlapping or misspelled text, right country highlighted, numbers match the script. Check length, audio loudness and that narration does not overlap.
9. Commit to videos/, push, then schedule with the raw.githubusercontent.com link: Shorts through Buffer, long videos through Metricool (see Publishing plan).
10. Record date, topic, title, sources and the Buffer or Metricool post id in LOG.md and push.

## Learn from every upload
Every run, before choosing a topic:
0. If the vidIQ tools are present, make ONE vidiq_channel_analytics call (5 credits): channelId UCF3WxXIJBTMncQpuQkIgNEw, dimensions ["video"], startDate 2026-12-28, endDate today, maxResults 200, metrics views, engagedViews, estimatedMinutesWatched, averageViewDuration, averageViewPercentage, likes, comments, shares. On Sundays use that one call for views by country (dimensions ["country"]) instead, to see the share from high ad rate countries. YouTube's numbers run a few days late, so a missing video means no data yet, not zero views. averageViewPercentage goes in percent_watched. See "vidIQ stays free" below. If vidIQ is missing, out of credits or failing, use Metricool only and say so.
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
- Used so far: 28 Dec flat map/list; 29 Dec 3D-look jungle scan/mystery story; 30 Dec flat map to globe/quiz; 31 Dec cut-paper/strange border explained; 1 Jan 3D low-poly diorama/one unbroken camera journey; 2 Jan blueprint cross-section/one strange object explained; 3 Jan pixel game/rapid list with wrong guess first; 4 Jan comic-book cartoon chase/what if you ran it; 5 Jan night map with lights/quiz.
- Before publishing, compare the new frames with the last 5 videos. If a stranger would think it is the same video with new words, change it.
- Generated scenes must look clearly animated. If any scene looks realistic, set the AI label. No paid video generators.

### No sameness (the user repeated this on 31 December 2026: no Short may look the same or like reused content, they want creativity and results)
- Before writing code, write one line in LOG.md: "Creative idea: ...". It is the one thing a viewer has not seen on this channel, such as a new world, character, camera trick, joke or twist. No creative idea, no video.
- Repeat what works (moving subject at once, one simple question, places people know), never how it looks. A returning format, such as the quiz, needs a new world, palette, music, caption style, opening line and ending.
- Do not copy a scene file and swap the facts. Helper functions may be reused, scenes may not.
- Put a contact sheet of the new video beside the last 5. Change it if two share the layout, palette or caption look.

### Like and subscribe animation (asked for by the user on 31 December 2026)
- Every new Short gets one short like and subscribe animation, about 2 to 3 seconds, drawn by us in that Short's own style. studio/states1.py buttons() is the pixel example. Never the same animation twice in a row: change the design, the trigger (cursor, character, vehicle, animal) and sometimes the moment.
- Place it at the end or just after the main payoff, never in the first half, never over a fact, map label or caption, and keep it above the bottom 20% of the screen where apps put their own buttons.
- Facebook has no subscribe button on reels, so make a second file that says FOLLOW (CTA=FOLLOW in states1.py) and use that one for the Facebook reel.
- Do not use the YouTube logo, do not promise rewards for likes or subscribing, and do not add a spoken request unless there is a real reason, such as a coming episode.
- Compare subscribers and the end of the retention curve before and after 3 January. If viewers leave when it appears, make it shorter or move it.

## Upload time test
Rotate Shorts through three US Eastern slots by publish date: A 12:00, B 16:00, C 19:00. In Karachi (winter time) that is A 22:00 the same day, B 02:00 the next day, C 05:00 the next day. 28 to 31 December 2026 are all A. From 1 January 2027 the order is B, C, A, repeating. From 14 March 2027 US clocks move forward, so each slot is one hour earlier in Karachi.
- Draw no conclusion until each slot has at least 4 videos that are 7 days old. Then compare median 7-day views, and check that weekday or one viral topic is not the real cause.
- If one slot's median is at least 25% higher, use it for 2 of every 3 Shorts and keep testing the others with the rest. If not, call it no clear difference and keep rotating.
- YouTube says publish time is not known to affect long-term performance, so topic, hook and percent watched matter more. Never delay a good video for the clock.

## High ad rate audience
On 30 December 2026 the user replaced the US-only target: viewers do not have to be in the US, but should come from countries where ads pay well.
- Main three, chosen by the user on 30 December 2026: **United Kingdom, United States and Australia**. Next: Canada, Ireland and New Zealand (together with the main three, the core group). Also welcome: Switzerland, Norway, Denmark, Sweden, Netherlands, Germany, Austria, Belgium, Finland, Singapore. Estimates by dynamoi.com (December 2026) rank the US, Switzerland, Norway and Australia highest. Published ad rates are estimates and differ by source, so use them for the order only.
- Topics: rotate places these viewers know or care about. Over any 10 Shorts aim for about 3 on the US, 3 on the UK, 2 on Australia, and 2 on a question that works in all three. Long videos rotate between the three as well, after the first one on 4 January. Broad "your country" ideas suit all of them.
- Wording that works in all of them: clear plain English, American spelling. Say miles or feet and show kilometers or meters on screen too. Comparisons should be understood outside the US (a soccer field, the Eiffel Tower), or give two. Avoid "here in America" and US-only jokes.
- Never pretend a video is about a country to win its viewers, and never pick finance, health or other barred topics for their ad rates. The niche stays geography.
- Times: in January slot A is 5 PM in London and 4 AM in Sydney, slot B is 9 PM in London and 8 AM in Sydney, slot C is midnight in London and 11 AM in Sydney. B is the only slot awake in all three. Keep testing all slots, but when a topic is about Australia prefer B or C, and when it is about the UK prefer A or B, by swapping within the rotation.
- Measure: share of views from the UK, US and Australia, then the core group and the wider list, from the Sunday vidIQ country report or YouTube Studio screenshots. Never estimate it. Baseline, Superpowers on 30 December: Ireland 17%, Canada 14%, UK 13%, so at least 44% from the core group. Track it in LEARNINGS.md every Sunday.
- Longer videos matter most for ad income. Aim for 8 to 10 minutes when the topic holds it, because videos over 8 minutes can carry ads in the middle once the channel is monetized. Never pad a video to reach 8 minutes.

## Hold rule
The user is away until about 27 January 2027 and wants steady daily progress. If something fails, fix it, or switch to a simpler topic, so the day still gets a video. Retry a failed upload once. Leave a day empty only if no version passes the checks, and say why in LOG.md. Never publish a broken video or one that may break YouTube's rules just to fill a day.

## YouTube rules check (before every publish)
Compare the finished video, title, description and tags with YouTube's Community Guidelines, inauthentic content and altered content rules. It must be original, not misleading, not near-identical to earlier videos, not shocking, free of other people's material, and correctly labelled. Once a week, search for changes to these rules. If the channel shows a strike, warning or removed video, stop publishing and tell the user.

## Protect the channel and future monetization
The user asked for this on 29 December 2026. YouTube's monetization page bars mass-produced or templated videos ("inauthentic content") and reposted material ("reused content"), and one breach can end monetization for the whole channel.
- Every video needs its own research, angle, script and scene design, and something a viewer could not get by reading a list. If only the names or numbers differ from an earlier video, do not publish it.
- Only our own drawings, code, narration, music and sounds, plus public-domain map data. Never copy another channel's script, title, thumbnail or shot order. Keep sources in the description.
- One Short a day and three long videos a week is the most, never more to chase money. Drop a video rather than publish a weak one.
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

### Army, war, population and comparison topics (the user suggested these on 1 January 2027)
- Allowed as geography: the map must explain the answer. These are optional ideas, not a quota (user, 1 January 2027): use one only when it looks like the strongest choice for that day. Try population and comparison first, and drop any type that does worse than the other topics.
- Army rankings: use one clear measure, such as active troops, name the source and year on screen, and say when figures are estimates. Never call one army "the strongest" as fact.
- War scenarios: past wars, or how terrain protects a place, with no named attacker. No current wars, no "who would win" between real rivals, no disputed territory, no injuries or deaths shown, no glorifying. Draw symbols, arrows and terrain. This keeps the videos within the existing never list and safer for ads.

## Long videos
Use the "Planned long videos" list in BACKLOG.md first, in order.
From 4 January 2027: Monday, Wednesday and Friday (US Eastern dates). Publish at 17:00 US Eastern (03:00 Karachi the next day) when that date's Short is in slot A, and at 12:00 US Eastern (22:00 Karachi) when it is in slot B or C, so the two are hours apart. 1920x1080, 6 to 10 minutes (8 or more when the topic holds it), own thumbnail, file under 95 MB. One clear question answered in depth, with varied scenes. Skip the day if it cannot be done well.

## YouTube post settings
type short or video, privacy public, category EDUCATION, madeForKids false, isAiGeneratedContent false for clearly animated maps.

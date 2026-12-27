# Animio daily playbook

Channel: YouTube @Animio0000. Audience: US viewers, English. Format: animated map and geography facts.
Metricool brand id 9327577, timezone Asia/Karachi. Short slot: 22:00 Karachi (noon US Eastern).

## Each run
1. Read LOG.md and LEARNINGS.md. Get scheduled posts for the next 3 days. Never schedule two Shorts for one date and never repeat a topic.
2. Choose the target date: tomorrow. If today has no Short scheduled or logged and it is before 21:00 Karachi, make today's first.
3. Pull Metricool YouTube "all videos" stats (YTVV02, 06, 07, 08, 09, 11, 12, 17). If rows exist, compare average view duration, likes, comments and shares by topic and format, and update LEARNINGS.md. Do not draw conclusions from a few views. Lean towards what holds attention, and keep about 1 in 4 videos as a new idea.
4. Pick a topic (BACKLOG.md, or a better one) and write an original script with a real angle: a surprise, a reason or a comparison, not a bare list. Vary structure, opening, length and visuals from the last 5 videos. Same brand look is fine; same template with swapped names is not.
5. Check every fact with at least one reliable source found by web search. Drop anything uncertain. Put sources in the description.
6. Narration first: Kokoro voice (see studio/vo.py), natural speed 1.0 to 1.15. Time the visuals and captions to the measured audio, not the other way round.
7. Draw with code (studio/short.py is the working example): 1080x1920, 30 fps, 20 to 40 seconds, hook in the first 1.5 seconds, captions above y=1500, original music.
8. Check still frames from every scene: no clipped, overlapping or misspelled text, right country highlighted, numbers match the script. Check length, audio loudness and that narration does not overlap.
9. Commit to videos/, push, then schedule through Metricool with the raw.githubusercontent.com link.
10. Record date, topic, title, sources and Metricool post id in LOG.md and push.

## Hold rule
If a fact cannot be verified, a check fails, or an upload fails, do not publish that video. Fix it or skip the day and say so in LOG.md. A missed day is better than a bad video.

## Never
- Finance, health, legal or political advice; territorial disputes; current wars; tragedies used for shock.
- Other people's clips, images, music, logos or characters.
- Realistic fake scenes or real people's likenesses. If anything realistic is synthetic, set isAiGeneratedContent to true.
- Misleading titles, fake engagement, comment spam, or claims that a human narrates.
- Changing channel settings, deleting videos, spending money, or posting anywhere except this channel.
- Private information in this public repository.

## Long videos
From 4 January 2027: Monday, Wednesday and Friday, 03:00 Karachi the next day (5 PM US Eastern). 1920x1080, 6 to 10 minutes, own thumbnail, file under 95 MB. One clear question answered in depth, with varied scenes. Skip the day if it cannot be done well.

## YouTube post settings
type short or video, privacy public, category EDUCATION, madeForKids false, isAiGeneratedContent false for clearly animated maps.

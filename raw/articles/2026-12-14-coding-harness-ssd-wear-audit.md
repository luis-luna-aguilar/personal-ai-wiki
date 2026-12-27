---
title: 'Auditing Coding Harnesses and Desktop Apps for SSD Wear'
type: article
publisher: carteakey
url: https://carteakey.dev/blog/auditing-my-fleet-for-ssd-wear/
published: 2026-12-14
---

Skip to main content

- 

- 
- 
- 
- 
- 
- 
- 

- 
- 
- 
- 

 Outline

- 
- 
- 
- 
- 
- 
- 
- 
- 
- 

Join the conversation

Have thoughts, questions, or counterpoints? Drop them in the thread below.

 Jump to comments

[Agents]

# Auditing Coding Harnesses and Desktop Apps for SSD Wear

 AI Assisted - Written with AI as a creative partner. AI helped with research, drafting, or wording; I edited the result. Credits for source ideas and adapted material are listed separately.

 One Antigravity session wrote 471 GiB on my Mac. How to check your own drive and find the process doing the writes.

 Dec 14, 2026

 9 min read

 - views

 AI Assisted

 #Agents

 #Tooling

 Copy as Markdown

 View Raw (.txt)

 Outline

- 
- 
- 
- 
- 
- 
- 
- 
- 
- 

First it was the Codex CLI SQLite TRACE bug back in July, and today it's Antigravity CLI writing 287 GB in 3.5 hours for a 25 MB log. Went to check my own machines and sure enough an idle agy session on 🍎 m1-server had already written 471 GiB.

That was the total over 46 hours. I missed the burst, so I can't tell how much of it came from rewriting that log. Figured I'd check every other harness and app I run while I was at it.

Update2026-12-19

In the original issue, noobjun reproduced the log rewrites on macOS with 1.5.30 and saw them stop with a fresh 1.5.31 process. The updater had replaced the binary on disk while the old process was still running. Check the version in the running session's log and restart after updating.

## Measuring writes without an agent #

df -h looks normal while a 20 MB file gets rewritten thousands of times.

If you're wondering whether to move OpenCode to a hard drive, I'd start with suicidaleggroll's suggestion on r/LocalLLaMA. Check the same drive twice, 24 hours apart, on a normal workday. With smartmontools installed, these are the commands for my machines. Use smartctl --scan to find yours.

# Apple Silicon Mac
smartctl -a /dev/disk0

# Linux NVMe
sudo smartctl -a /dev/nvme0

Save both readings of Data Units Written. Subtract the first raw count from the second and multiply by 512,000 to get bytes written by the host. A difference of 100,000 units is 51.2 GB. If you're using the converted totals in brackets, just subtract those, though rounding can hide small changes.

My 🍎 m1-server went from 45.9 to 60.9 TB in 143 days, about 105 GB/day. For scale, 471 GiB is about 506 GB, nearly five days of writes at that pace. On 💻 m2-air the increase was 13.1 TB over the same period, about 92 GB/day.

If the total jumps, check the Disk tab in Activity Monitor on macOS or iotop on Linux while it's happening. On Windows, check Resource Monitor's Disk tab. A process that's already exited won't show up in a live check.

## Hardware wear across six NVMe drives #

NVMe SMART · percentage_used across six drives
### The 128 GB drive reported 84% used. The next highest was 14%.
Source: smartctl (macOS) + Scrutiny (Linux) · 2026-12-14Data

%
128G Linux NVMe84
256G Linux dev14
1TB Linux root13
256G MacBook Air 28
256G MacBook Air 15
500G Linux media3

Back in July I had assumed the 128 GB Patriot P300 NVMe in 🗄️ fx505 was healthy because Codex's log DB on it was small. In December it reported 84% used, 70.64 TB written over 10,751 power-on hours, 100% available spare and zero media errors.

I originally wrote that I had 10-13 TB left. I got that wrong. Percentage Used is the controller's estimate of endurance consumed. It can go past 100%. Patriot lists 60 TBW for the P300P128GM28. I can't predict a failure date from either number.

That machine also runs 35 Docker containers on Btrfs. I don't have a history of per-process writes going back 10,751 hours, so I can't split those 70.64 TB between the containers, the agents and everything else.

## Harness and app disk writes #

I divided each process's cumulative disk writes by its uptime. These are averages over different workloads. I left agy out of the chart because its 246 GiB/day would flatten everything else.

OS disk writes per day of process uptime
### My local Codex build wrote more per day than either Hermes instance
- 1Codex daemon (Linux)4.05 GiB in 44 h · local build2.2 GiB/day
- 2Hermes (Linux)5.17 GiB in 2.7 days1.9 GiB/day
- 3Hermes (macOS)10.10 GiB in 6.9 days1.5 GiB/day
- 4cfprefsd (macOS)10.84 GiB in 7.5 days · shared daemon1.5 GiB/day
- 5Unsnooze (macOS)1.89 GiB in 6.9 days0.274 GiB/day
- 6Herdr (Linux)1.34 GiB in 7.6 days0.176 GiB/day
- 7OpenCode (macOS)1.06 GiB in 6.9 days · v1.19.60.154 GiB/day
- 8Claude Desktop0.50 GiB in 3.4 days0.147 GiB/day
- 9Pi0.014 GiB in 46 h0.007 GiB/day
- 10Orcherd0.009 GiB in 7.4 days0.001 GiB/daySource: macOS and Linux process counters, excluding Antigravity · 2026-12-14

On the Mac, Codex 0.177.4 wrote only 83.5 MiB in 40 hours. Claude Code CLI, ZCode, Zed and Orcherd were quiet when I checked.

### Hermes on Linux #

On 🗄️ fx505, Hermes showed 5.17 GiB of disk writes against 236 MiB of logical writes. That's still less than 2 GiB/day.

Hermes polls state.db, kanban.db and shared-state.db. I changed these settings in ~/.hermes/config.yaml on Linux and left the Mac on FULL.

database:
 journal_mode: "wal"
 synchronous: NORMAL
 wal_autocheckpoint: 2000
 temp_store: 2

Without matching before and after readings, I can't say how much that saved or isolate synchronous as the cause. With SQLite in WAL mode, NORMAL can lose recent commits after a power failure or system crash. Check the app's own settings. Running PRAGMA synchronous in a separate shell shows that connection's setting.

### OpenCode's 13.8 GB empty database #

On 🧠 Yeti, ~/.local/share/opencode/opencode.db was 13.83 GB on a root partition with 19 GB free. I checked how many pages SQLite could reuse.

sqlite3 -readonly "$HOME/.local/share/opencode/opencode.db" \
 'PRAGMA page_count; PRAGMA freelist_count;'

3,512,001 of 3,540,643 pages were free (99.2%). After stopping OpenCode, I ran PRAGMA wal_checkpoint(TRUNCATE); VACUUM; and the file shrank to 110 MB. On 🍎 m1-server it went from 187 MB to 70 MB.

That got me disk space back. It tells me nothing about how fast OpenCode was writing. SQLite can reuse those pages on its own. If you need the space, stop the app, back up the database and check free space first. VACUUM can require up to twice the original file size in extra space.

### Muse.app hiding behind cfprefsd #

On 💻 m2-air, cfprefsd had written 10.84 GiB in 7.5 days. During one sample it was doing about 203 KiB/s. Nothing in the app list pointed straight at it until I checked which preferences had just changed.

find ~/Library/Preferences -name '*.plist' -mmin -2 -ls

Meta's Muse.app was rewriting a 620 KB preference file, com.meta.endo.plist, every few seconds. The 10.84 GiB belongs to the shared preferences daemon. I'd have to compare similar intervals with Muse running and closed to put a number on its share.

Spotlight's corespotlightd and spotlightknowledged together wrote 3.88 GiB in 7.6 days across the Mac. I could still find metadata for agent database files after adding .metadata_never_index in subdirectories. Thanks to sammcj for catching that in the Reddit thread. To exclude a folder, use Spotlight Search Privacy. Press Cmd+Shift+. in the picker to show hidden folders.

## Ongoing monitoring #

Five months passed between my July Codex check and noticing 🗄️ fx505 at 84%. I hooked my Linux drives into Scrutiny on 🍓 rpi and scheduled the Python script's --json snapshots for my SQLite dashboard.
Snapshot dashboard combining Apple Silicon smartctl, Linux diskstats + Scrutiny SMART, and per-process harness write alerts.

For a simpler setup, schedule the SMART check once a day and alert on the change in bytes written. Pick a threshold after a few ordinary workdays. A sudden jump is a reason to check running processes even if Percentage Used hasn't moved.

For disposable builds and test databases, a RAM disk can help. Check findmnt -T /tmp on Linux before assuming it's in RAM. tmpfs can swap and its contents disappear on unmount. Keep your work and agent history on persistent storage.

## Audit your own machine #

Download audit_ssd_wear.py and run it from the directory you saved it in. It uses the Python standard library.

python3 audit_ssd_wear.py
python3 audit_ssd_wear.py --hosts local mac-mini linux-box

The script runs without sudo. On Linux that gives you writes since boot and the processes you can read. For lifetime wear use SMART or pass --scrutiny-url. The Mac check uses smartctl on /dev/disk0.

If you use agent skills, the same check is available there too.

npx skills add carteakey/skillrex --skill ssd-wear-audit

### Did the fix work? #

For OpenCode I could check the file size right away. For Hermes I'd run the same workload twice and compare how many bytes it wrote each time. The drive's 84% wear reading won't go down either way.

To check your own fix, take three readings of Data Units Written. Take one at the start, one after 30 minutes of normal work and one after repeating that work for another 30 minutes with the change in place. Subtract the first reading from the second, then the second from the third. If the raw count climbed by 20,000 units before and 5,000 after, that's 75% fewer writes for the same work.

My local copy of ssd-wear-audit (v1.3) does that comparison automatically. Check python3 audit_ssd_wear.py --help for the line about chaining two --since runs. If it's missing, use the SMART readings above. Keep the JSON files private because they can contain command-line arguments.

umask 077
python3 audit_ssd_wear.py --json > start.json
# Run the workload for 30 minutes.
python3 audit_ssd_wear.py --since start.json --json > before.json
# Change one thing and repeat the workload for 30 minutes.
python3 audit_ssd_wear.py --since before.json

The second interval includes the cost of the fix itself. If you just rebuilt a database, take another reading after things settle. If you restarted the app, compare the drive totals. The new process starts with fresh counters.

## Changelog #

Date
Note

2026-12-23
Shortened the post and removed two results I never finished measuring.

2026-12-19
Added the 24-hour check and the before-and-after comparison. Corrected the endurance estimate, process comparisons and SQLite advice after the Reddit discussion.

2026-12-15
Corrected the Spotlight advice and linked the Python script.

2026-12-14
Initial post.

## Sources and acknowledgements

- 

Google Antigravity CLI: 287 GB written in ~3.5h for a 25 MB background task log (#1641) · FaridSafi

Task log rewrite measurements on Linux. In the comments, noobjun retested the fix on macOS with a fresh 1.5.31 process.

- 

OpenAI Codex CLI SSD wear issue (#28224) · 1996fanrui

Earlier TRACE-to-SQLite SSD wear bug that prompted my first drive audit in July 2026.

- 

Scrutiny (Hard Drive S.M.A.R.T Monitoring) · Jason Kulatunga (AnalogJ)

Self-hosted SMART web UI and collector used for NVMe wear reporting on Linux.

- 

Guys - please check your SSD wear · r/LocalLLaMA discussion

suicidaleggroll suggested comparing SMART readings a day apart. sammcj flagged the Spotlight exclusion issue and Fauropitotto suggested scheduled alerts.

- 

NVMe SMART log · libnvme contributors

Definitions of Percentage Used and Data Units Written.

- 

P300 128 GB specifications · Patriot Memory

Endurance rating for part P300P128GM28.

- 

proc_pid_io(5) · Linux man-pages project

What write_bytes and wchar count.

- 

PRAGMA synchronous · SQLite

Durability trade-off when using NORMAL in WAL mode.

- 

VACUUM · SQLite

How SQLite reuses free pages and how much space a rebuild can require.

- 

Spotlight Search Privacy · Apple

How to exclude a folder from Spotlight searches.

- 

smartctl(8) · smartmontools contributors

Drive discovery and SMART commands.

- 

View disk activity in Activity Monitor · Apple

Where to inspect disk activity on macOS.

- 

Tmpfs · Linux kernel contributors

Swap and persistence limits for temporary filesystems.

 Updated Dec 23, 2026

Reading tracker

Unread · saved only in this browser

 Mark as read

 Upvote this post: 

 0

 Thanks for your upvote!

 Ask agentcart

## 

 React to this post

 👍
 Helpful
 0

 ✨
 Delightful
 0

 🚀
 Shipped it
 0

 💡
 Interesting idea
 0

 👀
 Watching this
 0

## 

 Related Posts

 When Computers Finally Speak Human

The end of programming as we know it

 Ramblings on Running an Army of Very Smart Five-Year-Olds

truly the year of the agents

 I built a tool to measure how AI-like a website writes. Then I scanned my own.

aidar tracks stylistic signals associated with AI-era writing across the web

 ~ a quiet place at the edge of the internet ~
 after night coast, ascii.rest ↗

carteakey

## Read

- Writing

- Notes

- Snippets

- Folio

- Feed

## Me

- About

- Now

- CV

- Projects

- AI

- Uses

## Logs

- Life in data

- Gallery

- Vibes

- Walls

- Quotes

## Site

- Search

- Stats

- Changelog

- Bookmarks

- Newsletter

- Guestbook

- Support

 Made with ❤️ · Eleventy + Tailwind · Colophon · © Kartikey Chauhan 2026

 support
 0
 0/7 secrets
 ? shortcuts

 ESC

 ↑↓ navigate · ↵ open · ⌘K toggle

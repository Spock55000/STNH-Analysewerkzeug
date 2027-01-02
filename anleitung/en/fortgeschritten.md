# A.R.G.U.S. for advanced users

For everyone who hunts for bugs in the mod Star Trek: New Horizons (STNH) themselves and manages lots of reports. All you need is Stellaris, the mod and the tool. Downloading, starting and your first report are covered in the [guide for beginners](anfaenger.md). Everything involving AI and the details for looking things up are in the [guide for experts](experte.md).

Folders, settings, cases and the start file keep their old names, even under the name A.R.G.U.S. The tool never changes the mod. So Fork (a program used to fetch the beta) and Steam notice nothing. The principle: whatever is in the report has either been tested in the game or is backed up by the files.

Write in English from the start, as nothing is translated at this level. Text from the game in “…” may stay in your own language. Buttons, areas, fields and tick boxes are shown in bold here.

- [1. The window](#1-the-window)
- [2. Bug hunting](#2-bug-hunting)
- [3. Bug report](#3-bug-report)
- [4. Discord](#4-discord)
- [5. Log errors](#5-log-errors)
- [6. Managing reports](#6-managing-reports)
- [7. Retest and follow-up](#7-retest-and-follow-up)
- [8. Answers from the developers](#8-answers-from-the-developers)
- [9. Suggestions](#9-suggestions)
- [10. Report repo](#10-report-repo)
- [11. Mod versions](#11-mod-versions)
- [12. Test plan](#12-test-plan)
- [13. After playing](#13-after-playing)
- [14. Settings](#14-settings)
- [15. Tables and windows](#15-tables-and-windows)
- [16. Log and problems with the tool](#16-log-and-problems-with-the-tool)
- [17. Known limitations](#17-known-limitations)

## 1. The window

- At the top, the mod is on the left (hover over it to see the full path), and on the right are the search, the button with your role and level, **❓ Guide** and **⚙ Settings**. The version number is at the very bottom right and in the title bar. Clicking it shows all versions with their changes.
- The search finds places in the tool and your cases. Type a word, even an old one such as “Bug report”, and a click takes you there.
- A button with only an icon? Rest the mouse on it for a moment and it will tell you what it does.
- Below that are the areas: **🏠 Start**, **🐞 Case**, **📋 Reports** (an overview of all cases), **🔬 Check mod** (at this level: Log errors), **🧪 Test** (test plan and games) and **🔄 Versions**. What an area contains is shown one line further down.
- The areas can be rearranged with the mouse. If space gets tight, the last ones only show their symbol, and the name appears at the mouse pointer.
- **🏠 Start** shows cards for the things you do often, and below them cases you have started on the left and what is waiting for you on the right: questions, reports to retest, news from the report repo. **Adjust …** selects the cards.
- Do you still remember the nine tabs from before? “What is where now?” in the search shows where everything has gone.
- Right at the bottom you can see what the tool is currently doing (status line). **⏹ Cancel** appears at the top while something is running that can be stopped.
- You can change role and level at any time with the button at the top right, and the open case stays. The role (player, beta tester, developer) determines the cards on “Start” and the order of the areas. If a button leads to something from “Expert”, the tool offers to switch. An existing analysis stays readable at every level.

### Beta or public version

Under **⚙ Settings**, at **Version of the mod**, you choose the beta or the public version from the Steam Workshop. When you switch, the tool reads everything in again. The open case keeps its mod version, so start a new one for the other version. “New only” is kept separately for each version. A log counts towards the version that was selected when it was created. If the mod doesn't match the game version, a note is shown.

| What is different in the public version | |
|---|---|
| Forum | `stnh_bugs_forum`, the **↗ Forum** button opens it |
| Report | the same, with the line “Mod Edition: Public (Steam Workshop)” |
| “Please retest?” | hidden, there is no history of changes |
| “Save started with” | stays empty, enter it by hand if you know it |

Wherever the guides say “Beta”, they otherwise mean the selected version.

**My versions of the mod** under **⚙ Settings** → **Folders** takes as many copies of the mod as you like, each with its own name and what it is. **＋ Folder …** adds one, **＋ Find all in a folder …** finds all of them below a folder. With **✓ Report from this one** you choose what reports are made from. A folder without an answer counts as not public. **Take off the list** only removes the entry, never the folder. On the first start the tool only asks if something isn't clear. A development state never becomes the beta by itself. If you set the one in use to “Do not use”, the tool switches to the other one.

## 2. Bug hunting

Area **🐞 Case**. On the left are the three steps **Describe**, **Search** and **Report**, and below them what is already there (✓) and what is missing. A click takes you to the place. Above them is “Next” with the matching button. Nothing is locked, and you can jump to any step at any time. This heading and the next one still have their old names: “Bug hunting” is the first two steps, “Bug report” is the third.

![“Case” area, step 2 “Search”: on the left the three steps with ticks, in the middle the hits, on the right the matches with the code](bilder/fortgeschritten_1.png)

### Describe

- **＋ New case**: every bug gets its own case, even if it is in the same event (an event in the game). Example: a missing name and missing technologies in STH_borg.1007 are two cases and two reports.
- Describe the bug, or dictate it with Win + H. This may not work in every field. This text later becomes the “Problem” in the report, so describing it well once is enough.
- **Title:** is optional and is the same as in the bug report. If empty, these apply in turn: the first line you wrote yourself, the title from the screenshot, the event ID or key, the date. Whichever applies is shown in grey in the empty field. A key is the internal name under which the mod keeps something, for example `tr_might_5`.
- Spelling: unknown words in the title, description and bug report are underlined in red as soon as you pause while typing. Right-clicking shows suggestions and **Remember word**. Nothing is changed automatically. Keys, event IDs, paths, text commands, text in quotation marks and all words from the mod's texts are not underlined. German is checked by the Windows dictionary, and so is English if it is set up, otherwise by the game's vocabulary. All without the internet.
- “Already reported?” After the search and on loading, a note appears below the list of cases if another case (including archived ones) names the same event ID or the same key. Only your own cases are checked, not the forum.

### Pictures and saves (optional)

- In the game press Win + Shift + S, then **📋 Image from clipboard** or **🖼 File …**. Take the right screenshot: the one that shows the bug, for example the tooltip (the small window under the mouse) with the technologies, not an old event window. Before that, turn on `debugtooltip` in the game's console, so that the event ID and internal key are visible too. Type the most important things from the picture into the description.
- Each new picture is added. ◀ ▶ leafs through them, ✕ removes the one shown.
- **💾 Evaluate saves …** is highly recommended for bugs in the game mechanics.
  - With one save, the **Saves** tab shows the state of your empire: origin, civics, stock and income per resource, policies, technologies.
  - With two (Ctrl + click, before and after the bug, as close together as possible), it shows what has changed in your empire: technologies, traditions, modifiers, flags (markers in the script), variables, resources, triggered and pending events, destroyed empires. If the event that was found grants something, it states as a verified finding whether it arrived. The saves go into the bug report automatically.
  - Planets: if the description or search terms contain an ID from the debug tooltip (`[ID: #8258]`), the tool shows that planet's class, owner, station and deposits, including their definitions. It also reports if the matching station is missing or the resource is hidden from your empire (`visibility_prerequisite`).
  - Technologies: if the case names a technology (a key such as `tech_…` or the name from the game in quotation marks), a verified finding states whether your empire has researched it. One save on the bug report is enough for this; with several, the last one counts.

Collect while you play: save, screenshot with `debugtooltip`, a one-sentence note. Save the logs before you next start the game, as Stellaris overwrites them. In multiplayer the console is off, so `debugtooltip` doesn't work there. Then `error.log` and `game.log` are what count.

### Search the mod

**🔎 Search the mod** takes a few seconds. The tool pulls the **Search terms:** from the description, and you can change them. Under **Matches** you then see what was found:

- the event with its texts, trigger, granted technologies including `potential` (the condition under which they are available) and log lines;
- “Verified findings”, for example “Placeholder empty in the game” or “$schlüssel$ does not exist”;
- the “Trigger chain”, if the description contains an internal key (e.g. `PLANET_KILLER_SUPER_BIO_INFEST_0`, upper and lower case don't matter): object → on action (a trigger in the game) → event → effects. For mechanics bugs it also reports oddities in the script, e.g. empty branches in `random_list`. These point you to the spot, but not every one is a bug;
- the “Pre-check”: with every search, the tool itself looks up whatever can be looked up with certainty. What exactly is listed in the [reference section for experts](experte.md#the-pre-check-in-detail).

“Did you mean …?” If the case contains a key or event ID that exists neither in the mod nor in the base game, up to three similar names appear below the search terms. A click puts one into the search and searches again. The description only changes if the tick below is set. **is correct** means: spelt correctly, the key really is missing.

The **Dependencies** tab next to the matches shows: who fires the event, what does it need, what does it set, what does it fire?

- Expand a line with the small arrow to see the other ends, with file and line number. Clicking a line shows the place in the code underneath.
- “⚠ no place found” is a hint, not proof: the game sets some things itself.
- **include minor entries** also shows empire types, effects and the like. Any event ID can be entered at the top.
- For each case, the full list is saved as `abhaengigkeiten_<Event>.csv` in the debug folder.
- The unmodified mod and the base game (vanilla) are read, not your test mod.

Short of space: on small screens, first the hint texts and then the picture preview collapse by themselves, after which the left column can be scrolled. **ⓘ** and **▾ Preview** switch both by hand. The lines between the description and the results can be dragged, and double-clicking one puts it back.

A click on a hit shows only that place. **← All matches** above it (or Esc) takes you back to the whole text, to where you were reading.

### Continue to the report

**Continue to the report** leads to the third step. Once the case has been reported, **💬 Developer …** is shown at the top, followed by whether a message is waiting or you should retest ([section 8](#8-answers-from-the-developers)).

### Find similar bugs

**🔁 Find similar bugs** (above the hits) searches the whole mod for more bugs of the same kind. At present there is one kind: placeholders in texts whose target is never saved, e.g. `[ziel_x.GetName]` without `save_event_target_as = ziel_x`.

- This is a suspicion, not proof. Items that are probably harmless, or that already have a case, are shown in grey.
- Finds with the same cause take up one line and become a single draft. The bottom shows how many there will be. No draft is created for known ones.
- **Note** lists what else the script says about the name: only set as a flag, saving commented out, a similar name (typo?).
- In “Reports” the drafts are marked **found automatically**. Nothing is ever reported automatically. The right-click menu lets you delete them all at once, while reported ones remain.

## 3. Bug report

Area **🐞 Case**, step **Report**. In the middle are the fields in four blocks: “Case”, “Where and when”, “Game” and “PC”. In a narrow window there are fewer columns. On the right you see what is still missing, and the finished post.

1. **⇦ Take from the case** fetches the title, event, problem (your text), save and screenshot. Verified findings stay under **Matches** here, because they are in German.
2. Fill in the fields in English.
   - **Kind of bug** (optional): text, event, crash, balance or graphics. Then only the necessary fields are shown, and **▸ More fields** shows the rest. Anything filled in stays visible.
   - **Empire**: after the first letter, suggestions appear, first from your cases, then from your saves, then the mod's empires. You can also write freely.
   - Plus year, map (1400+ Map, 1400+ Map with borders or 3K Map), “What / where”, “Responsible”, last action and last event.
   - **Save started with** is the mod version with which the campaign was begun. It is read from the beta's .git folder (which holds the mod's history), the last 6 versions.
   - **Game settings** are read from the save: difficulty, AI aggressiveness and everything that differs from the usual, including the mod’s settings such as “Canon Mode”. **⚙ All …** shows the rest. The names are in English as in the game.
   - **Game mode** is set to singleplayer or multiplayer. The tool reads it from the save, and you can change it.
   - **Operating system** is filled in by the tool itself, e.g. `Windows 11 25H2`, and on Linux also the desktop environment and whether Stellaris runs directly or via Proton. Played on a different PC? Then change it in the field.
   - **Stellaris from** names the shop: Steam, GOG, Microsoft Store / Game Pass or other. If the tool isn't sure, the field stays empty. Only the name of the shop goes into the report, never the folder.
   - **Graphics card** and **RAM** go into the report automatically for crashes and graphics bugs, otherwise with the tick **In the report**. If there are several cards, please choose the one Stellaris runs on, and the tool will remember it. On Linux you enter the card yourself. The tool doesn't read serial numbers or computer names.
   - “PC” can be collapsed, and a short summary of its contents is then shown next to it. Everything is still included. If the operating system, the game mode or a wanted graphics card is missing there, it opens by itself.
   - **Needs a new game**: tick this if a fix doesn't take effect in a running save, see [section 11](#11-mod-versions).
3. Write the texts.
   - The summary or question for the developers is one to three sentences: the result and what you want to know. It is always shown in full at the top of the post.
   - Give a **Possible cause** only if you can back it up. If no fix has been tested, write a short question to the developer and remove the tick **Fix tested in the test mod**.
   - In the forum, problem and cause appear as a box (tick **Problem and cause in a box**).
4. **Tags** are the labels in the forum. The tool suggests suitable ones based on the kind of bug, the event, “What / where”, the cause and the files found. If it recognises no topic, only “Bug” is shown. With **🏷 Change …** you choose them yourself, and your choice stays. **Done** applies whatever is ticked, including an unchanged suggestion. Esc only closes. Discord allows five per post, and “Open” counts too.
5. Attach whatever helps: saves, screenshots, `error.log` and the **game.log excerpt** (lines with the event ID, automatic). Pictures from bug hunting are added by themselves when you open the tab, including ones attached later. If you change the list here yourself, it stays that way, and you fetch further ones with **From the case**. ✕ only removes a picture from the report; it stays in bug hunting.
6. Look at the traffic light at the top right above the post. It blocks nothing.
   - Orange: something necessary is missing (title, problem, mod version, the crash report for “Crash”), or there is still German text.
   - Grey: save, screenshot, steps to reproduce or summary are missing, or there is already a case about it.
   - Green: done.

### Crash

**💥 Attach Stellaris crash …** appears for crashes and graphics bugs. When Stellaris crashes, it creates a folder in `crashes`, next to the `logs` folder. In the window the newest one is preselected, older ones are listed below. Nothing is attached until you click. If the crash is older than your save or than one day, a note says so.

The folder goes into the report as a single `.zip`, without user name, player name and audio devices. Your original stays as it is. `minidump.dmp` is always left out: it contains the contents of the RAM, including names. If something is too big for Discord, it is left out, and the status line at the bottom says what. With the tag “Crash”, the crash report belongs with it. If Stellaris didn't create one, set the tick **There is no crash report**.

### Bug, suggestion or question?

If your text sounds as if something simply isn't built in (“still missing”, “too little”, “not implemented”), a note with three buttons appears above the post: **It is a bug, report it**, **💡 As a suggestion** (opens the preview for a suggestion) and **As a question** (puts “Question: ” in front of the English title). It blocks nothing, and after your choice it won't come back for this case. It also appears in the preview for the report repo.

### Private data

- If texts, logs or CSV files contain a path such as `C:\Users\Name\…`, it goes into the package as `C:\Users\<user>\…`. The same applies to `/home/Name/…` on Linux and to folders with your user name elsewhere, e.g. `D:\Eigene\Name\…`. The computer name becomes `<pc>`. The originals stay as they are.
- Finally, the tool checks whether your user name is still anywhere in the package, including in `.zip` files and saves, and names the file for you. You have to change it yourself.
- Pictures are called `picture_1.png`, `picture_2.png` and so on in the package, on follow-ups and in the report repo. If you mention one by name in the report, the new name appears there. Your originals keep their names. The tool doesn't check what can be seen on screenshots.
- In the package, saves are copies without player names; your original stays as it is. If a save has an unusual structure, it doesn't go into the package. The tool tells you and offers the page that tries it in the browser. A save that you only link to still contains the names.
- If the save is already attached to a reported case with a link, “Do not upload, just link” appears under the saves. If ticked, the post contains the link and the file doesn't go into the package. The content is compared, not the name.

## 4. Discord

You get onto the mod's Discord server with the invitation [discord.gg/pdg](https://discord.gg/pdg). **↗ Forum** above the preview opens the bug forum that matches the case's version: “stnh-beta-forum” or “stnh_bugs_forum”.

1. Press the **▶ Step** button one time after another and paste into Discord each time (Ctrl + V): search words (check for duplicates) → title → message 1 → attachments → further messages as replies. The attachments also go in with Ctrl + V, all at once (Discord accepts 10 files per message). The step creates the package folder itself. The button waits out the forum's 5-second lock.
2. Click the tags that the last step names, for example “Open”, “Bug”, “Event”.
3. Enter the **Link to the post:** (in Discord: right-click the post → Copy Link). This sets the case to “reported”. Later you set it to confirmed, fixed or rejected. **↗** opens the post in the Discord app, or in the browser if you don't have the app. Pressing Enter in the field immediately opens the preview for the [report repo](#10-report-repo), if **Also to the report repo** is ticked.
4. Report related cases with the same cause (e.g. the same pattern in other events) as a reply in the existing post, not as a new report.

**⌨ With key F8**: set the tick, then stay in Discord: F8 → Ctrl + V → F8 → Ctrl + V … A small window at the top right shows what is currently copied, as well as notes, e.g. for more than 10 files. After the last step the F8 key is released again. As long as the tick is set, F8 does nothing in any other program, not even in Stellaris. For a different key: in the file `einstellungen.json` at `discord_hotkey`, e.g. `Strg+Alt+N`.

**Long report: short post, rest as a file**: if the report doesn't fit into one message, a shortened version goes into the post and the full text is attached as `report_details.md`. The summary always stays complete; only problem and cause are shortened. A long fix is in the attachment, and the post refers to it. Without the tick, the report is split into several messages.

**Use Discord** under **⚙ Settings** → **Messages** switches all of this off. Reports then only go to the [report repo](#10-report-repo), follow-ups and retests too. Links that are already in your cases stay. The developers can also switch Discord off for everyone; it then says so once at the top of the window. If you set the tick yourself, your choice counts.

If the Discord app does nothing when opening a post, right-click the button and choose **↗ Open in the browser**. To change it for good, use **Open posts in** in the settings.

## 5. Log errors

Area **🔬 Check mod**, **📄 Log errors**. **▶ Evaluate** reads the errors that Stellaris itself writes into `error.log`. The list also includes the backups from `logs\backup`.

- Messages of the same kind are on one line with count, file and line number. Expanding it shows each one.
- **New only** (red): did not yet exist with the previous mod version. The comparison only works once the tool knows logs from two mod versions. Line numbers, figures and names of empires and fleets don't count. If the list is empty only because of this tick, it says so, with the button **Show all**.
- **Only with script location** hides messages without a file.
- “No longer seen” doesn't mean it is definitely fixed: some errors only occur in certain games.
- **→ Create case** turns the selected line into a case with the message, the place in the code and the log attached. The tool never creates cases by itself. If there already is one, its status is in the **Case** column.
- With a test mod in the playset (the list of mods in the launcher), its errors are in the log as well.

## 6. Managing reports

Saving is automatic: shortly after typing, after the search, when the package is made, when another case is loaded and on closing. The list of cases at the top of the “Case” area shows “last” and “created”, and the loaded case is marked “◀ current”. You can switch cases while the search is running: the result goes into the case it was started for.

### The overview

The **📋 Reports** area shows all cases in a table. In the “Developer” role it is called **✅ Tasks**, see [Tasks for developers](#tasks-for-developers).

- At the top, filter by status or tag, or search; on any suitable heading you can also use **▾** to filter by several values at once. The drop-down lists at the top show the same thing, and if it doesn't fit, they say “several”. You can also filter open questions on “Title”. Clicking a heading sorts.
- Double-clicking opens the case. An archived one returns to the list.
- Archived cases are hidden. The button to the right above the table shows their number and displays them until the next start, including search hits. Under **⚙ Settings** you can show them permanently with **always show**.
- When cases are selected (several with Ctrl or Shift + click), a bar appears above with everything that can be done with them: **Set status:**, **🏷 Tags …** and **⧉ Merge …**. It is quicker with a right click → **🏷 Change status**: one click changes the case. If it is in the report repo and you have rights there, the status goes there publicly at once, the last line of the menu says so beforehand. **↩ Undo** then stays at the top of the window for a moment.

### Status

The name in the forum is in brackets, and it also appears when you hover:

- draft, ready, reported (Open), confirmed, accepted (To be Fixed)
- fixed in development (Fixed in Dev), please retest (Pending Beta Testing)
- partly fixed (violet, doesn't exist in the forum), tester says: fixed (light green, also Pending Beta Testing in the forum)
- works as intended (Working as Intended), user error (User Error), fixed and rejected (Closed)

“ready” means: the report is finished and only needs to be pasted. Merging doesn't change it, and with the link it becomes “reported”. “fixed” is for the team to close a case, and you can still select it by hand. Older cases have no status until you choose one in the “Report” step.

### Tasks for developers

Do you work on the mod? Choose the “Developer” role at the top right, and **✅ Tasks** then shows the open reports from the report repo in order: the worst at the top, then crashes. At the top you filter by area and by who is working on it.

![“Tasks” in the Developer role: on the left the open reports with status and severity, on the right the selected one with the place in the code and the buttons](bilder/fortgeschritten_2.png)

- The selected report is on the right: place in the code, how to reproduce it, save and problem. **Next ▶** moves on.
- **🙋 I'll take it** tells everyone that you are working on it. If someone was quicker, nothing is sent, and it says who. **↩ Release again** takes it back.
- **❓ Question …**, **✔ Fixed in dev** and **Intended** set the matching status. The **Severity** choice says how bad the bug is. **↩ Undo** then appears briefly at the top of the window.
- All of this is a public comment under your GitHub name. You need to be signed in and have rights in the report repo for it. Viewing works without.
- **🌐 Fetch as a case …** creates a case of your own from it, **↔ Compare this place** shows the place in two versions of the mod.

### Tags for many cases

**🏷 Tags …** changes all selected cases at once. **Use suggestion** gives every case without tags its own suggestion, while existing tags stay. The table has a column and a filter for this. The list of tags is under **⚙ Settings**.

### Merging

If several drafts have the same cause, select them and click **⧉ Merge …** (also via right-click). The preview shows what will result, with a + in front of new attachments. At the top you choose the **Main case**, which keeps its title and report. Descriptions, tasks, pictures, saves and files from the others are added, identical ones only once. The others then stay unchanged in the archive, and “Location” shows what they were merged into. A click on “Open case” brings them back. Items in the test plan then point to the main case. An old analysis stays readable. Whether the cases were played with the same settings is shown by **⚙ Compare settings …** when you right-click several selected cases. That is a hint, not a cause.

### Archive and deleting

- Right-click in “Reports”: move cases to the archive or delete them, several at once too. Deleted cases, including their case folders, go to the Windows Recycle Bin. First you are asked to confirm, with all titles listed, and with a warning for reported cases. The debug log and bug report folders stay.
- **More**, **🗄 Move to the archive …** in bug hunting moves cases to the archive (`faelle\_archiv`): Yes = selected case, No = all except the current one.
- **🗑** in bug hunting discards the open case: after a confirmation it goes to the Recycle Bin, with a warning for reported cases. If it has never been saved, only the fields are cleared.

### Where the cases are kept

For each case there is a file `faelle\<Anlagezeit>.json` and a folder `fallordner\<Fall-ID>`. Pictures and saves are copied there as soon as you attach them. That way the state is preserved, even if the game overwrites an autosave. If you remove an attachment, the copy disappears too. The same save in many cases takes up space only once, as the case folders share the file. It only disappears with the last case that needs it. Copies from older versions are merged by **💾 Merge identical saves** (under **⚙ Settings**) after a confirmation.

## 7. Retest and follow-up

### What should I retest?

**🔁 Please retest?** (Reports area, beta only, after every new version) shows reported and confirmed cases whose files have changed since they were reported. “itself changed” means: exactly this event, object or text. “only the file changed” means: something else in the same file. Cases with the status “please retest” are listed there automatically: if the bug is gone, “Retested” turns it into “tester says: fixed”, otherwise back into “confirmed”. A case only appears again when something changes once more after the retest.

### Recording the result

**🔁 Retested …** is available for reported cases in the bug report and in “Reports”, there also via right-click.

- Check the mod version, choose the map (leave empty if it doesn't matter), tick **in a new game** if needed and choose **✓ Is fixed** or **✗ Problem is still there**. **＋ Another map** adds a second line with its own result.
- Below, write what is new or different, with a picture or save if you like. The English addendum is put together automatically.
- **✓ Record**, **📋 Copy** and **🌐 To the report repo** record the result on the case. Next to “✓ Record” you can see beforehand which status it will lead to: if everything is fixed, “tester says: fixed”. If it works on one map and not on another, “partly fixed”, followed by “2 of 3 fixed”. If the case was already further along and the problem is still there everywhere, back to “confirmed”.
- For each map, the last retest with the same mod version counts, even across several days. When the last missing map is added, the case turns light green. In “Reports” you see the maps when you hover over the status.
- At the top are all retests and which map is still missing with this beta.

### Follow-up

**➕ Follow-up …** (in the same places, only for reported cases): did you notice something else later? Write it under **What's new?**, with a location, picture or save if you like. The report and status stay as they are.

- The English text appears below, and you can change it. At this level your text appears there untranslated.
- **📋 Copy** is for the forum. Copied doesn't mean sent yet: afterwards, tick **is in the forum**. **🌐 To the report repo** is available if the case has a report there. After a confirmation, the text appears there as a comment, and the tool sets the tick itself. Anything that has long been in the forum can be entered here and ticked straight away.
- Saves only ever go out as a copy without player names, whether you copy them for Discord or add them to the report repo. If the names can't be removed safely, the save is left out, and the window names it.
- In “Reports”, the **Addenda** column shows what has been added: “➕ 1” is a follow-up, “🔁 1” a retest. Anything not yet passed on is shown with “open”. You can filter by this, also at the top under “Status”. In the window the same appears in the **Type** column.

## 8. Answers from the developers

If a developer writes under your post in the forum, paste their text under **💬 Developer …**. The button is at the top of the “Case” area once the case has been reported, in the “Report” step next to “Case status” and in “Reports” for the selected case, there also via right-click. If the team has a question in the report repo, “Start” shows “1 question”: a click brings the question into the history. The number of messages is in brackets. This gives the case a history: all messages on the left, the selected one on the right.

- **This is:** choose what kind of message it is: Question, Bug confirmed, Fix confirmed, Is built in, Removed, Please test, Intended, Not a bug, a suggestion, or Just for information. Below, you see what happens next. If the message only names some of the keys from the case, that is shown too, before you change the status.
- If a different status fits, it is shown below, and **Use this status** switches to it. It never changes by itself. You can also see and change it at the top of the window; it is the same one as in the bug report. Next to it is its name in the forum, for example “please retest · Pending Beta Testing”.
- Write your answer yourself. **📋 Copy answer** puts it on the clipboard, and the message then counts as answered. Nothing is sent automatically.
- “Not a bug, a suggestion”: then two buttons appear. **💡 Continue as a suggestion** sets the case to “works as intended” and opens the preview for the suggestion, or the suggestion that already exists. **Only create a suggestion** leaves the status alone, if only part of it is meant. The case is kept with its link and history. In “Reports” the status shows “→ Suggestion”, and in the suggestion **↗ Its case** takes you back. Nothing is sent. If the case is in the report repo and you have rights there, **🌐 Also mark it as a suggestion in the report repo …** appears as well: after a preview, the comment “Kind: Suggestion” arrives there, and the report becomes a suggestion.
- **🗑 Delete** above the message (or Del on its card) removes just that one, after a confirmation. **↶ Undo** brings it back as long as the window is open.
- In “Reports”, 💬 is shown in front of every case with messages, and clicking it opens the history. 💬❓ means: a question is waiting for an answer. The filter **open question** shows only those. Other messages aren't waiting for an answer.
- The developer's name stays on your PC and doesn't go into any package or request.

## 9. Suggestions

**💡 New suggestion** (in “Reports”, in Beginner mode and in bug hunting as **💡 Not a bug? New suggestion**) is for when something isn't a bug, e.g. upkeep that is too high.

- Three fields per point: how is it now? What do I suggest? Why? Please write in English. **＋ Point** collects more, even over several days. Saving happens automatically, and double-clicking in “Reports” opens the suggestion again.
- Dealt with? Remove the tick at **in the post** or delete the point with ✕.
- **📊 Income from save game …** adds one line per resource, several at once too. The names are those of your empire; for the Undine, for example, `sr_crew` is called “Bio-Forms”.
- The **▶ Step** button first copies the title, then the post. With the tick **⌨ With key F8** this works without leaving Discord. **Texts as boxes** can be switched off. After copying, it tells you what comes next: send it, create a thread if you like, enter the link.
- At the top it says which channel it belongs in: beta goes to `stnh_beta_suggestions`, the public version to `stnh_suggestions`. That stays so, even if you switch afterwards.

**💡 From this case …** (bug hunting) turns the open case into a suggestion. **Take over the texts from the case** copies the description and report into the three fields. Read and change the preview first, then apply it. The case is kept, and afterwards the same button opens its suggestion. The same can be done in “Reports” by right-clicking a case: **💡 Turn into a suggestion …**. If the case is still a draft, the tool then asks once whether it should go to the archive.

## 10. Report repo

The [report repo](https://spock55000.github.io/stnh-reports/) is the public collection of reports on GitHub. The route to Discord still exists alongside it.

### Reporting a case

The tick **Also to the report repo** is next to “Needs a new game”. With it, the preview opens as soon as you have entered the link to the post and pressed Enter. Otherwise, below the link you see “It is in the forum. Also into the report repo?” with **🌐 Preview and report …**. The same window is opened by **🌐 Report to the reports repo …** below the package folder. Signing in and sending work as in the [guide for beginners](anfaenger.md#finally-the-report-repo). In addition:

- Never enter a code that someone else has sent you. The access is stored in the Windows credential store, and **Sign out of GitHub** deletes it.
- Before creating anything, the tool checks on GitHub whether a report already belongs to this post. If so, it doesn't create a second one and only remembers the link. If the check fails, nothing is reported. Afterwards the case shows “✓ In the forum and in the repo” with both links.
- If someone else wrote the report behind your link, the tool asks: Is that you? A “Yes” remembers the name if the report was imported from Discord, and never asks again. If it is only the same bug, the case stays linked to it. If the link was wrong, the case is a draft again afterwards. Until you answer, no status goes there. Your names are under **⚙ Settings** → **Messages** at **Your name in older reports**.
- If the case is already further than “reported” and you have rights in the repo, the status can go along straight away as a comment if you wish. Graphics card and RAM go along if they are in the bug report.
- After reporting, the window shows which files you still need to attach, with buttons for the folder and report. Drag them into a comment in the browser and tick **attached**.
- Saves are already in the folder as copies without player names, packed as .zip, because GitHub doesn't accept .sav. If a save has an unusual structure, the tool makes no cleaned copy and refers you to the page [files.html](https://spock55000.github.io/stnh-reports/files.html). Logs always go via this page. A dump of the RAM (`minidump.dmp`) is never included.
- The tool attaches pictures itself if a recent version of the GitHub CLI program (`gh`) is present and you are allowed to write to the repo. You can view and deselect each picture beforehand. Otherwise they are in the list too.
- **📎 Add files later …** (in “🔄 Compare” under “Only yours”) shows all reports that are still missing files.

### Comparing

**🔄 Compare** (at the top of “Reports”) compares your cases with the report repo, read-only. They are matched via the link to the post.

- **New reports in the repo**: fetch the selected ones, several at once too. If “Maybe the same as” follows, it concerns the same event or key.
- **Statuses that are newer in the repo**: something changed there but not on your PC. **Take all** sets them on your PC, **↩ Undo** takes it back. **Different on both sides** shows what changed on both sides, only then you have to decide. The further one of the two is suggested.
  - **The repo’s** takes over the status from there. **Keep only here** changes nothing in the repo, and the tool only asks again once one of the sides changes. **Later** puts it off until the next comparison. With the tick **Show decided ones**, a line comes back.
  - **🌐 Send mine to the repo …** also works for several selected: a window shows all lines with old and new status. Only your click there writes the comments, one after another with a short pause. **Stop** works at any time. If an error occurs, it stops by itself and says what has already gone out. For this you must be signed in to GitHub and have rights in the report repo, otherwise the reason is shown.
  - The same exists on the case: if the repo has a different status, **🌐 Give the status to the repo too …** appears in the bug report.
- **Answers from the team**: comments that the team has written under your cases in the report repo. **💬 Put into the history** adds the selected ones to the history with the developer, with name, date and a preset for “This is:”. **Not needed** hides them. Each comment only comes in once. Your own, those from the bot and bare lines such as “Status: Fixed” are not listed here, and nothing changes the status by itself. The same goes for your suggestions; there you find them afterwards under **💬 Answers**.
- **Only yours**: reported cases that are missing there. **🌐 Report …** opens the case with the preview. **🌐 Report all missing …** shows a list of all cases with a post in Discord, or only the selected ones if you have selected several and click “Report …”. Clicking a line shows exactly the text that will be made public. Where something stands out (leftover German, your user name, possibly already there), the tick isn't set. Only **🌐 Report 12 publicly** (the number is that of the ticked ones) sends them off, one after another with a short pause. **Stop** works at any time, and the next run carries on with the rest. Here too, the tool checks before each report whether it already exists.
- **Deleted in the repo** appears when one of your reports no longer exists there. For each case choose **Detach from the report**, **Report again …**, **Leave as is** or **🗑 Case to the recycle bin …**. Nothing changes by itself, and nothing is sent to deleted reports any more. After detaching, the tool asks whether the case should go to the recycle bin, too.
- Afterwards, in “Reports”, the columns **Repo no.** and **From** show what is there. The name stays in this list and doesn't go into any case, package or request to an AI. If the repo already knows an event, the bug report says so below the traffic light.
- At the start and every 30 minutes after that the tool looks by itself, read-only. The button then shows a number. Under **⚙ Settings** → **Messages** you switch this off (**Look for new reports at startup**) or change the interval (**Then look again every**). Nothing gets into your cases until you click. If somebody else changed the status there, “Reports” shows it with 🌐 in front. The tool also looks when you open “Reports”, at most every five minutes.
- For developers: if you open a report that is still “Open”, it can be set to “Seen” in the report repo by itself, visible to everyone. The first time, the tool asks. After that **↩ Undo** is offered every time, and there is a switch under **⚙ Settings** → **Messages**. 👀 shows in “Messages” and when comparing what someone from the team has already seen.

### Is a report still up to date?

**Still current? …** shows in a large window whether the places a report names have changed: the places on the left, “Then” and “Now” side by side on the right, changes in colour and with signs. The button is available when comparing, in the test pool and with a right-click on cases with a report. On cases without a report and on places found, the same way is called **↔ Compare with another version**. It is only a comparison, without AI, and the result stays on your PC. Changed does not mean fixed: only the game shows whether a bug is really gone, and that is what **✅ To the test plan** is for. If the reported version is not on your PC, you choose another one at the top. When a new beta arrives, a strip at the top of the window offers to check all open reports at once. By hand you do that when comparing with **Which reports does the new beta affect? …**, also for reports you have not fetched.

### Fetching a case

**🌐 Get case …** (at the top of “Reports”) opens a report from the report repo as your own case: enter the number or link, look at it, **Create case**. Title, texts, tags, version, map, empire, status and link come with it.

- The tool only downloads attachments and pictures once you agree. Name and size are shown first. Downloads come only from GitHub, and only what is known to be a picture, text, archive or save.
- If there is already a case for this report, it can be supplemented if you wish: it only receives what it is missing, and your texts stay.
- The text comes from other people, and the case says so too. It is only read, nothing is sent.

## 11. Mod versions

The **🔄 Versions** area shows what is different between two versions of the mod. **A** and **B** each have one choice that opens a list: all versions from your settings, and under each its commits with version and date. At the top you type part of the name, version or date to search. **▶ Compare A with B** shows what is different in B compared with A, read-only. **⇄ Swap** swaps the two, **🕘 Recent** brings back an earlier pair. You do not need a beta for this.

- If a folder has a Git history, its last five versions are in the list, **Show older ones …** shows more. When a new beta has arrived, it is set against the one you already know by itself. If you have changed something in the folder yourself, it is listed as “with your own changes”. Without Git there is only the folder, and the tool compares file by file.
- If A is newer than B, the tool says so but does not stop you. If both are the same, the button is grey. If there is nothing to choose from, **⚙ Enter folders …** leads to the list.
- **📋 Summary …** copies a short version in English, for example for Discord: what is new, what is fixed according to its status, and what exists only in development so far. If one side is not public, the tool asks first.
- Reports from the reports repo that name a changed place are shown with their number. Changed does not mean fixed, only the status says that.
- The comparison is by events, script objects and text keys, not by lines. A click shows old and new.
- What to test first? Events, maps and everything that already had reports are at the top. **✅ Put into the test plan …** turns them into points for the test plan, and you choose beforehand. On purpose, this doesn't work from the development state.
- **Text missing** shows new objects without English or German text. If the source has a Git history, a click on the row also shows when the file was last changed.
- **Concerns** shows at the top what belongs to your cases (including archived ones): perhaps a bug has been fixed. If there is a report on it in the report repo, its number and title are shown there, and a double-click opens it. For viewing, the website opens everywhere; a right-click also offers GitHub.
- New game? Some changes don't take effect in a running save. For maps it says “New game needed”, and for preset empires, start systems, origins and events that only run at game start, “New game probably needed”. The second is a guess. If nothing is shown, the tool doesn't know. On the case there is the tick **Needs a new game** for this (bug report and “💬 Developer …”). In “Reports”, 🆕 then appears before the status.
- When Fork fetches a new beta, the tool reports it in the log and reads the mod files in again.

## 12. Test plan

**✅ Test plan** in the **🧪 Test** area opens a separate window with the items you want to check in this round. It can sit on another monitor, even when the tool is minimised.

### Getting items

- **🌐 Plans from the developers …** fetches open test plans from the report repo's page: select, look, import. State and notes are kept if you fetch a plan again later. A plan never changes your own items, even if they have the same name. Each item shows which plan it comes from. It only goes online after your click, read-only and only to this one page, without signing in and without any information about you or your PC.
- **🧪 Test pool …** shows who is testing which point from these plans right now. **✋ I test this** takes a point and puts it into your test plan, **↩ Give back** frees it again. **Results from my test plan** collects what you have ticked off there. At the bottom you see exactly what goes out, and only **🌐 Send publicly** sends it as your comment under the plan. You need to be signed in to GitHub for that. Nobody is locked out, and after 14 quiet days a point is free again. If the list is empty, it says why. If a point comes from a report, a double-click opens it. Below the table, **↗ View report**, **↗ View plan** and **Open my case** open what belongs to the selected point. Developers create a point themselves with **🌐 Point for other testers …**, in a new or an existing plan. The whole text is shown first. If several people test the same point, all names are shown, and next to them each result with version and note. If the results differ, that is important information and not a mistake. **Not tested by me yet** hides what you have already checked.
- **From file …** reads a text list: one line per item, `[ ] 1.2 Handel`, with the description indented below it. More on this: [format of the text list](experte.md#format-of-the-text-list).
- **📋 2 of 6 lists** at the top unfolds your lists: from a file, from a developers’ plan, from “Mod versions”, or your own points. A tap on the row ticks it, and only points of ticked lists are in the table. Unticking deletes nothing. **All** and **None** tick or untick all of them at once, and from eight lists on there is a search field. Rename or remove a list with a right-click or with **List**. Files in the folder `testplaene` show up there by themselves, **📂 Open folder** takes you to it. If a list says “new version”, a tap on that reads the changed file. State and notes are kept.
- **＋ My own point** and **✎ Edit** for typing them in. They are sorted by empire, then by heading.
- **Empire …** enters the empire for all items that have none of their own, including for a list already imported. When importing, the question appears by itself, with a suggestion taken from the text.

### Ticking off

- **✓ Yes, fine**, **– Cannot be tested** and **⏳ Later** jump to the next open item. With **✗ No, a bug**, the item stays put so that you can write a note.
- **✗ No, a bug** also creates a draft, with the time, picture and newest save. So: in the game press Win + Shift + S, select an area, then tap “No, a bug”. The open case stays as it is, and nothing is analysed. **↗ Open draft** takes you there. A picture is only used once. If an old one is still on the clipboard, please remove it from the draft with ✕.
- By touch: swiping scrolls the list, text and note, and tapping selects an item. The scroll bars are wider for this. A long press shows what a button does without triggering it.
- You can drag the dividers between list, description and note; a double click resets them. In a wide window the table is on the left. In a small one the four big buttons give way first, and in the end the part with description and note scrolls.
- The window is only visible over the game in windowed or borderless mode, not in true full screen.
- **Reopen all** starts a new round: state and notes of the ticked lists are cleared. Beforehand, everything is backed up in `testplan_<Datum>_<Uhrzeit>.json`. Drafts stay as they are.
- After every change it saves automatically to `testplan.json` next to the tool. On the right above the note you see when it was last saved.

### Items for reported cases

**🔗 Link a case …** is for items that re-check a case already reported. In a text list this also works with the line `Fall: 2026-12-25_232901` (the identifier is the file name of the case).

- **✓ Yes, fine** records a retest there, and the case becomes “tester says: fixed”. If several items belong to the same case, only once all of them pass. The addendum is then ready (**➕ Reply …**), and only you can send it.
- **✗ No, a bug** opens “Retested” with “still there” and your note, instead of creating a second case. **This is a different bug** creates a draft after all.
- If you change the answer, the case gets its previous status back, provided nobody has changed it since.
- If nothing is linked but the item sounds like a reported case, the tool asks before creating the new draft. It never links by itself.

## 13. After playing

If the tool runs alongside while you play, it shows a short overview after you quit Stellaris:

- New messages in `error.log`: ones that weren't in any earlier log. The selected ones go into the draft, and the first five kinds are already selected. The very first time, there is nothing to compare with yet.
- The last save and new screenshots since the start, from the game (F11) and from Windows. Please deselect anything that doesn't belong.
- If Stellaris crashed, this is shown at the top, with date and time. With the tick, the crash report goes into the draft.
- Is a draft worthwhile? The tool explains known messages in simple words when you click the line. It only says what the message itself says. Unknown ones get no explanation.
- **→ Create draft** turns it into a case in “Reports”. The open case stays as it is. Messages that differ in only one value share one line in the draft, with all values. Below, choose **One collective case** or **One case per cause**. The button says how many drafts will be created.

To switch it off: the tick **Show after playing** in the window or **Overview after playing** under **⚙ Settings**. It doesn't appear in Beginner mode. The tool changes nothing in the game, it only checks whether it is running.

### Game logs and games

Stellaris empties `game.log` and `error.log` at every start. After playing, the tool saves both compressed in the folder `spiellogs`, one folder per game. If it was not running, it catches up at the next start. Under **⚙ Settings** → **Game logs** you switch this off, or on with **Save logs in the background too** even while the tool is closed. There you also read in the backups of the old scripts. The logs stay on your PC because they contain names of other players. **🎮 Games …** in the log errors tab shows for each game which years you played when. If you loaded an older save, the discarded years are dashed and count nowhere. If it was only a quick look at an old state, the tool asks what counts.

**Back up saves while playing** in the same settings is off by default. When it is on, the tool copies every new save into the folder `spielstaende` while you play, with date and time in the name. This also keeps the autosaves that Stellaris would otherwise overwrite. The copies need space: one save is usually 5 to 15 MB.

**📈 Economy …** in the “Games” window shows how the player empires develop: fleets, income, stocks, trade deals and subjects with what they hand over. Choose a game on the left, then **▶ Evaluate**. Every save is one dot, so the more are backed up, the more exact it gets. **Choose saves …** also takes files from another folder, for example the host’s. “What stands out” lists numbers, not verdicts: click a row and below it you read how it can come about harmlessly. Nothing is evaluated until Stellaris is closed.

Below it you see how many seconds a game year took and from when on it takes longer. That is a hint, not a cause: pauses and a different speed are not in the log. Two games can be put side by side. Dots on the timeline are cases you created while playing, and the messages from `error.log` show the game date. **📊 Open in the log analyzer** opens the game in the browser, with economy, wars, rankings and map. This part is by Grinsel and needs no internet. Population and empires are only included if logging is switched on in the game: Contacts → Adv Diplomacy → Advanced country data logging options. Above it are the game’s settings from its newest save, **⚙ Settings …** shows all of them.

## 14. Settings

**⚙ Settings** at the top right is there at every level. On the left you choose the area, and everything takes effect immediately.

- **General**: version of the mod, spelling (**Underline unknown words**), overview after playing and **Language**. The choice with the flag (German, English, Finnish) switches the whole interface at once (English = British); the forum post stays English. The debug log, save evaluation and CSV stay in German. To improve translations: `sprachen.json` (German text → `en`, `fi`), then restart the tool.
- **I am** (under “General”): player, beta tester or developer. Developers get two more lines under “Folders”, for the development state and for the folder for publishing. Both are not public, and nothing from them gets into a report. You choose the same with the button at the top right. Only you see it.
- **Appearance**: colour, shape, size, colour blindness, icon and pinning to the taskbar. What is available is listed under [appearance in detail](experte.md#appearance-in-detail).
- **Folders**: mod, Stellaris, logs, saves and saved Stellaris states. ✓ means found. If ⚠ appears after “Folders”, one of them wasn't found. Clicking the mod at the top left of the main window opens this area directly.
- **Messages**: archive, tags, **Use Discord** and how often the tool looks in the report repo.
- **Maintenance**: **🔎 Check the setup** shows with ✓ and ✗ whether everything is running, and says what is missing. **🧹 Clean up debug folder** lists all folders with title, date and size. “⚠ case no longer exists” means that the case for it no longer exists. Selected ones go to the Recycle Bin after a confirmation. The open case and `fehler.log` always stay.
  **⬆ Check for a new version …** only exists in the package without a Python installation; otherwise Fork fetches the new version. Before installing, the tool backs up the old state, including cases, suggestions, test plan and settings, into a folder `_sicherung_…`. It doesn't touch pictures and saves. Before you click **⬆ Install and restart**, the window shows what is new.
  **Check for a new version once a day**: the package asks about this once, on the second start. Nothing goes to the internet without a yes. If there is a new version, an arrow with the new number appears instead of the version number, and a click opens the same window.
  **🧹 Clean up old backups** shows the `_sicherung_…` folders with date and size. Selected ones go to the Recycle Bin after a confirmation, and the newest one always stays.
- **About A.R.G.U.S.**: version and reporting a problem.

### Language

**Language** is under ⚙ Settings, in the General area. German, English and Finnish are complete. If a text is missing in another language, it appears in English. Anything translated by an AI is marked as such there. **✏ Report a wrong text …** next to it helps to improve it: find the text, type in the correct text, copy it and send it yourself on GitHub.

## 15. Tables and windows

- Tables: clicking a heading sorts, and the small **▾** on it filters. Right-clicking a heading offers columns and widths, right-clicking a line offers copying. Everything else is under [tables in detail](experte.md#tables-in-detail).
- Searching in texts: Ctrl + F in any text box, e.g. in the matches. Enter jumps to the next one, Shift + Enter back, Esc closes. A highlighted word is taken over straight away.
- Second monitor: all windows open again where you last had them. **⧉** (to the right of the “Matches” … tabs and above the bug report preview) shows the text in its own window. It stays up to date there, and the window remains visible when the tool is minimised. You can't edit the text there.

### What the colours mean

The same rule everywhere. There is always a word or a sign with it.

- Red: broken, or it cannot be undone. Buttons that cancel, discard or delete are wine red.
- Orange: you need to do something here. The most important button is orange too.
- Green: done.
- Blue: clickable or selected.
- Grey: for information only.

## 16. Log and problems with the tool

At the bottom right are **🗒** (log), **🩺** (debug log), **🛠 Report a problem** and the version number. Point at a symbol to see its name:

- **Log**: all status messages since the start.
- **Debug log**: what you have operated in the tool and what is running in the background, live and read-only. “Show:” selects a type, e.g. case; errors are always included. Ctrl + F searches, **📂 Open folder** takes you to the files. If you scroll up, you can carry on reading in peace. Both windows remember their position and reopen at the next start if they were open when you quit. The choice “Error” shows only what went wrong in the tool, with the details. After an error the red button takes you straight there.
- **🛠 Report a problem** is for bugs in the tool itself, not in the mod. The former crash report is part of it. The button is also in **⚙ Settings** and in the debug log. After an error in the tool, “⚠” appears on the button. If you report through the browser, the window then asks whether it worked and only empties the fields after your yes.
  - A title and three short fields are enough. The tool adds the rest itself: version, crashes and program errors, the result of “Check the setup”, a few settings and the last buttons pressed. The open case and a picture only go along if you want them to.
  - The tool removes keys, sign-ins, your name, your computer's name, full paths and addresses from your network. Everything that goes out is shown at the bottom, and you can change it.
  - **📋 Copy** and **💾 Save …** are for passing it on, **🌐 Report on GitHub …** creates the report publicly in the tool's repo. If you are signed in to GitHub, this happens directly, and you see the title and text first. Without signing in, the browser opens: the title is already there, and you paste the report with Ctrl + A and Ctrl + V. Nothing is sent automatically.
  - **🤖 Copy state for an AI …** describes as text what the tool is showing right now, for an AI that helps you. You see it first. Cases, typed text, keys and paths aren't included.
  - After a crash, the tool asks about it at the next start. This also happens if Windows ends it while shutting down. If it doesn't start at all, the report is there as `debug/startfehler.md`.

**📂 Debug** under “More” in the “Case” area opens the folder with all the steps of the current case. What is in this folder and what the tool records on freezes and crashes is described in the [reference section for experts](experte.md#the-debug-folder).

## 17. Known limitations

The save evaluation only looks at your own empire and at planets whose ID you give, not at fleets or individual AI empires. It can't check conditions using the mod's own triggers (queries), e.g. `has_ancrel`, and says so.

Notation Station — sheet music and tab for your band
=======================================

Write drum, guitar, bass, vocal and keys parts on a step grid or piano roll,
and Notation Station turns them into proper sheet music and tab you can play along
with, loop, slow down and print.


INSTALL IT (works offline, free, no account)
---------------------------------------------
Installing puts Notation Station in its own window with an icon. The full
guide, with every step, is in help.html (next to this file) and at
https://notationstation.ca/help.html

  Windows   Open notationstation.ca in Edge or Chrome.
            Edge: ... menu > Apps > Install this site as an app.
            Chrome: the install icon at the right of the address bar, or
            the ⋮ menu > Cast, save and share > Install page as app.
  Android   Open notationstation.ca in Chrome: ⋮ menu > Add to Home screen
            > Install.
  Mac       Open notationstation.ca in Safari: File > Add to Dock > Add.
            (Or Chrome, as on Windows.)
  iPhone /  Open notationstation.ca in Safari: Share button (square with an
  iPad      arrow) > Add to Home Screen > Add. Do install it: Safari deletes
            a website's saved songs after about a week without a visit; an
            app on the Home Screen keeps them.

No internet? Use this download (below).


GETTING STARTED
---------------
1. Open Notation Station in its own window (no address bar or tabs):
     Windows:  double-click "Open Notation Station (Windows).cmd"
     Mac:      double-click "Open Notation Station (Mac).command"
               (the first time, macOS may say it's from an unidentified
               developer: right-click it, choose Open, then Open again)
     Linux:    run "Open Notation Station (Linux).sh"
   These use Chrome or Edge (or Brave, Vivaldi, Chromium) in app-window mode.
   With none of those installed, Notation Station opens as a normal browser tab.
   You can also just double-click Notation Station.html to open it in a tab.
   Tip: while it's open, pin it to the taskbar / keep it in the Dock.
2. A demo song loads the first time. Press New for an empty song, then add the
   instruments you need (More › Parts & mix, or the buttons on the empty sheet).
3. Click a cell in the step grid to add a note. Press Space to play.

You can also drop a song, Guitar Pro, MusicXML or MIDI file onto the window
to open it.

Your songs are kept in this browser as you work (the File menu lists them). Use Save
to get a .json file you can back up, send to bandmates, or open on another
computer. To try the demo song again later, Open the file in "Example songs".

Notation Station also lives online at https://notationstation.ca/ :
the same app, always the newest version. On a phone or tablet, open it and use
"Add to Home Screen" (iPhone/iPad: Share → Add to Home Screen; Android: menu →
Install app) to get it as an app that works offline.

An internet connection is needed the first time for the fonts, and whenever
you export a PDF. Everything else works offline.


THE BASICS
----------
- Sheet: click anywhere on it to move the blue start marker; Play starts there.
  Stop pauses where you are. Drag across bars (or shift-click) to select them;
  click empty paper or press Esc to clear.
- Editor (under the sheet): pick the part to edit. Drums use the step grid,
  other parts use the piano roll. Bar settings sets the meter, beat grouping,
  grid (8ths, 16ths, 32nds, triplets), section labels, chords, lyrics,
  repeats and endings. Meters can be x/4, x/8 or x/16 (13/16 and friends);
  /8 and /16 bars take a beat grouping such as 2+2+3 or 4+4+5.
- Triplets and other grids: the buttons above the counts set each beat's
  grid. Click one to cycle 8ths, 16ths, triplets, 32nds and 16th triplets
  (sextuplets), so one bar can hold 16ths in beats 1–2 and a triplet fill in
  3–4. Bar settings → Grid sets the whole bar. Notes never move when you
  change a grid; a beat whose notes need a finer grid switches by itself
  (its button shows red).
- Note types (drums): click the Normal button to cycle Normal / Accent /
  Ghost / Flam, or press N A G F.
- Piano roll: click to add a note, drag right to lengthen it (past the end of
  the bar to hold it over). Pick a technique (palm mute, hammer, slide, bend,
  dead note) and click a note to add or remove it.
- Copy just some notes: shift-drag over cells (or shift-click row names),
  Ctrl+C, move the blue marker, Ctrl+V. Bar tools copy whole bars; Paste ▾
  (Ctrl+Shift+V) pastes only the instruments you pick.
- The bar above the sheet: Play, bar, tempo (BPM), Loop, Click (count-in is in
  its ▾), Show (the part on the sheet, or the full band), Mute, Solo, then on
  the right: zoom − / +, volume − / +, full screen and the settings button.
  With a guitar or bass showing, Both / Notes / Tab picks how it's written.
- The settings button (sliders, right end of that bar) opens three groups:
  Sheet (layout, repeats as %, write out repeats, drum key, follow at top),
  Practice (loop count-in, same bars) and Band & mix (which
  parts play, Parts & mix).
- App settings (gear, top right): theme and text size.
- File (top bar): New, Open, Save, the songs in this browser, setlists,
  auto-save and backups, MIDI export.
- Play along live: with one part showing (Show: Drums, Bass…), "Mute drums"
  (or press M) mutes that part, so you can play it yourself while the
  rest of the band plays and the sheet follows. Solo plays only that part.
- Export PDF ▾: print what's on screen, or every instrument as its own chart
  (one PDF each, or one PDF with each part on new pages).
- Full screen (the corners button) shows only the chart, drawn with your
  sheet settings; Edit at the top brings the editor up over it and the
  sliders button opens the sheet settings. Esc closes the editor, then full screen.
- On phones and tablets the editor slides up over the sheet: drag the handle
  on its top edge to make it taller or shorter. ▾ tucks it away; "▴ Editor"
  brings it back. On a phone the player sits along the bottom of the screen;
  swipe it sideways for Click, Loop, Mute and the rest.


NEW IN 0.10.0 beta 7
--------------------
- Show → "Choose parts…": any mix of the band on the sheet (bass + guitar,
  bass + drums …). Only the sheet: everything still plays.
- Duplicate ▾: "This part only" (now the default) copies the part you're
  editing into the next bar(s) and leaves the other parts there alone;
  "All parts" adds a copy of the whole bar(s) as before.
- Drag across bars on the sheet to select them: past the top or bottom edge
  the sheet scrolls and keeps selecting.


NEW IN 0.10.0 beta 6  (notation pass, part 1)
--------------------
- Guitar and bass: notes left ringing are written one note at a time, the way
  a printed part (or Guitar Pro) writes an arpeggio, with "let ring" and a
  dashed line over the tab for as long as they keep sounding. No more stacks
  of tied chords. Playback is unchanged.
- Rhythms are written the standard way: a dotted quarter on the beat (4. 8),
  quarter-half-quarter, 8th-quarter-8th, quarter-note triplets as one triplet
  over two beats, a whole rest for an empty bar; beat 3 of a 4/4 bar stays
  visible (tied) everywhere else.
- 60 new notation tests, each written the way a printed part reads.


NEW IN 0.10.0 beta 5  (0.10 Feel, part 1: shuffle and swing)
--------------------
- Bar settings → Song feel: Shuffle (swing 8ths), Swing 16ths, each full,
  medium or light. Write straight; the sheet prints the feel next to the
  tempo ("♩ = 120 Shuffle") and playback swings the off-beats. Written
  triplets play as written; 6/8-type meters aren't swung.
- The playhead stays with the written notes while it swings.
- Share links carry the feel (older versions play it straight); the full
  MIDI export is swung too (drums-only export stays on the grid).
- Everything in stable 0.9.19.


NEW IN 0.10.0 beta 4
--------------------
- Everything in stable 0.9.18 (Send feedback, start marker lined up).


NEW IN 0.10.0 beta 3
--------------------
- App settings (the gear): "Back to the stable app" (the stable app has
  "Try the beta"). In an installed app it stays in the same window.


NEW IN 0.10.0 beta 2
--------------------
- The beta lives at notationstation.ca/beta/ with its own songs, settings,
  grooves and backups: it can't touch the stable app's. The first time it
  opens, it copies your stable songs and setlists in (read only).


NEW IN 0.10.0 beta 1
--------------------
- Beta builds say "BETA" next to the name.
- Tab editor: the chord at the cursor shows beside the fretboard (worked out
  from the part's notes, slash chords included: E5/B). While playing it
  follows the music, holding the last chord through single notes.


NEW IN 0.9.19
-------------
- Open ▾ (or File) → "Download all songs (one file)": every song and setlist
  in this browser in one file. Open that file on any device to bring them
  back (newer copies win, nothing is duplicated). A reminder about once a
  month, after your first two weeks.
- iPhone / iPad in Safari: a one-time tip to add the app to the Home Screen,
  so Safari doesn't clear your songs after a week away.
- Send feedback opens an email to notationstationhelp@gmail.com with your
  version and device filled in.


NEW IN 0.9.18
-------------
- App settings (the gear): "Send feedback" copies a short report with your
  version and device filled in, to paste into a message.
- The start marker's triangle sits exactly on its dashed line, at any zoom.


NEW IN 0.9.17
-------------
- App settings (the gear) has "Try the beta": it opens the beta at
  notationstation.ca/beta/ (in the same window if you installed the app).
  The beta keeps its own songs and settings; it has a button back.


NEW IN 0.9.16
-------------
- Groundwork for a separate beta at notationstation.ca/beta/: the offline
  support keeps out of the beta's way. Nothing else changes.


NEW IN 0.9.15
-------------
- Tab editor: a middle click removes the note you click. A right click no
  longer puts a note down.


NEW IN 0.9.14
-------------
- The Show and Editor part menus always end with "+ Add instrument…", which
  opens Parts & mix right there.
- A new song with only drums showed "Full band" on the sheet while the menu
  said Drums: both say Drums now.
- The playhead and bar highlight keep running even if something else on the
  page hits an error while playing.


NEW IN 0.9.13
-------------
- Typing a bar number in the editor's bar counter edits in place: "Bar" and
  the number stay on one line.


NEW IN 0.9.12
-------------
- New songs and Guitar Pro / MIDI imports start with "Fit to screen" layout
  (songs you already have keep theirs: change it in Sheet settings).
- Editor: click the bar counter ("Bar 12"), type a bar number and press
  Enter to jump there (Esc cancels).


NEW IN 0.9.11
-------------
- 32nd-note triplets (12 to a beat, like the tom runs in Tom Sawyer bar 60):
  a new "32nd triplets" grid in the editor, counted 1 e & a, so every note
  sits on a grid line; the sheet writes them in groups of three with a "3"
  over each, the way printed charts and Guitar Pro do.


NEW IN 0.9.10
-------------
- Security: section names and song titles from someone else's file or link
  are always shown as plain text (in full screen they could become part of
  the page).
- iPhone / iPad: sound plays even with the silent switch on.
- Phones: the player bar sits clear of the iPhone's home bar (swiping there
  switched apps) and no longer scrolls sideways. It shows Play, the bar,
  tempo and the view; the ⋯ button opens the rest.


NEW IN 0.9.9
------------
- Sharper text on the sheet in every theme (letters had a thin outline that
  made them look bold and smudged, worst in dark mode).
- Chord names worked out from notes are calmer: at most one per beat, no
  slash basses (F#m, not F#m/C#), and names never run into each other.
- Follow at top keeps each line's chord names and section label in view.


NEW IN 0.9.8
------------
- While playing, the fretboard follows the music note by note (it used to
  change once a bar); when playback stops it shows the cursor's beat again.


NEW IN 0.9.7
------------
- Tab editor on phones: a number pad (0-12, +12 for 13-24) writes frets at
  the cursor. "Number pad / Fretboard" switches between the two on any
  device (phones start with the pad, tablets and computers the fretboard).


NEW IN 0.9.6
------------
- Fixed: clicking in the tab grid cut the note back to one cell. A new note
  keeps the chosen length; clicking a note keeps its length.
- Drag a tab note up or down onto another string: it keeps its pitch, the
  fret changes.
- The tools over the fretboard are compact icon groups (hover for what each
  does).


NEW IN 0.9.5
------------
- Tab editor: clicking a beat number (1 e & a) over the tab moves the cursor
  there, so the grid and the fretboard show that beat's notes (and plays the
  chord); it still sets where playback starts.


NEW IN 0.9.4
------------
- Tab editor: clicking a note plays it, and stepping with the arrows plays
  the chord on each beat. "Sound on / off" (over the fretboard) for quiet
  editing.


NEW IN 0.9.3
------------
- The buttons over the fretboard say what they do (Note to string above /
  below, Dead note, Delete); the "− len / + len" buttons are gone: the
  note-length buttons on the toolbar set new notes and the note you're on
  (− = . still work on the keyboard).


NEW IN 0.9.2
------------
- The tab editor has the tuning menu (next to Tab | Roll), the same setting
  as in Parts & mix. Notes keep their pitch; the frets follow the new tuning.


NEW IN 0.9.1: TAB EDITING, THE GUITAR PRO WAY
---------------------------------------------
- Click a string at a beat and a note goes in straight away (your last fret),
  selected: type a number to change it. Drag right to make it longer.
- → steps on to where the next note goes (the end of this one); Ctrl+→ one
  grid cell; ↑ ↓ another string on the same beat, to build chords.
- Alt+↑ ↓ moves a note to the next string with the same pitch.
- − = . : shorter, longer, dotted (new notes and the note under the cursor).
- A fretboard under the grid: click a fret to write it at the cursor; the
  chord on the cursor's beat shows as dots. (Hide it if you don't use it.)


NEW IN 0.9.0: THE TAB EDITOR
----------------------------
- Guitar and bass are written in tab: pick the part in the editor and
  choose Tab (Roll is the piano roll). Click a string at a beat and type the
  fret: 0-9, or two quick digits for 10-24 (1 then 2 = 12). The arrows move
  along the bar and across the strings; x writes a dead note; Delete removes.
  The length buttons set new notes and change the note you're on.
  Techniques, Accent and Ghost work as in the roll. Phones and tablets get a
  fret pad (+12 for the high frets).
- Notes keep the string they were written on, so the sheet's tab shows
  exactly what you typed. Guitar Pro files keep their own strings too.
- ? on the top bar opens the help page: installing on Windows, Android, Mac
  and iPhone / iPad, and a guide to everything in the app (help.html in the
  download).


NEW IN 0.8.17
-------------
- New, Open... and Save are back on the app bar. Open ▾: songs in this
  browser, the sample song, a shared link, setlists. Save ▾: auto-save,
  backups, MIDI export. (Phones keep the single File menu.)
- PDF breaks lines like the sheet on your screen (window size and zoom), so
  what you see is what prints; Big print stays as its own option.
- Full screen with the editor collapsed at the side: the EDITOR strip starts
  below the full-screen bar.
- The song title on the sheet and the PDF is 25% larger.


NEW IN 0.8.16
-------------
- Full screen with the editor docked beside the sheet: the editor's top bar is
  no longer hidden under the full-screen bar.
- Dark sheet drawn in dark colours directly: no more soft or doubled-looking
  text on scaled screens.
- Chords: a % bar written out shows the chords of the bar it repeats, and a
  bar with no chords typed gets them named from what the guitars and keys
  play (Em, G, A7, C/E...). Sheet settings > Chords: Typed + from notes,
  Typed only, or Hidden.
- Sheet settings > Highlight the bar: tint the bar being played (on by
  default), or just the blue line.
- Note types have proper icons (accent wedge, ghost note in brackets, flam
  grace note) in the editor grid, the picker and the help.
- Slides glide from the note before without a new pluck (bass and guitar).
- Phones: Undo and Redo on the top bar; PDF of the sheet in the File menu;
  songs with a fixed bars-per-line layout fit the screen.
- PDF export works offline: the PDF tools are built into the app.
- File > Open the sample song. The sample now has keys (electric piano),
  accents, a ghost note, a bass slide and chords on every bar.


NEW IN 0.8.15
-------------
- The app asks the browser to keep its storage, so songs saved in the
  browser aren't cleared when space runs low. (On iPhone and iPad, add it to
  the Home Screen as well; Safari clears websites not visited for a week.)
- Mac launcher: on a Mac with only Safari it now opens the app.
- A new empty song no longer shows a note left over from the last song.


NEW IN 0.8.14
-------------
- Safari fix (Mac, iPhone, iPad): playback could run with no playhead and no
  notes lighting up, because WebKit reports its audio timing on another
  clock. The app now checks it against the audio clock and falls back to
  that. Found by testing on WebKit, the engine Safari uses.


NEW IN 0.8.13 (0.8 Real sound, finished)
-----------------------------------------
- Keys sound real: Electric piano (a sampled 1977 Rhodes, the default),
  Piano (a sampled upright) or Organ (drawbar organ with a rotating-speaker
  wobble). Pick it in Parts & mix for a keys part.
- Vocals: a sung "ooh" with a soft swell and vibrato in place of the beep
  (no free vocal recordings were available, so this one is still synthesized).
- Accents and ghost notes on guitar, bass, keys and vocals: the Normal /
  Accent / Ghost picker works on every part (N, A, G or T). Accents play
  louder with > over the note; ghosts play soft, in brackets on the notes
  and the tab. With Accent or Ghost picked, click a note to mark it.
  Guitar Pro accents and ghost notes and MIDI velocities come in; MIDI
  export, share links and copy / paste keep them.
- Shift+T steps through the technique on guitar and bass.
- Chord symbols show over every guitar, bass and keys part (tab-only parts
  too), over the vocals when they're the only pitched part, never over drums.


NEW IN 0.8.12
-------------
- Bar type "Same as previous (%)" is now "Same As Previous Bar".


NEW IN 0.8.11
-------------
- The editor says when a bar also plays somewhere else: "Edits here change
  every pass of the repeat and bar 3 (%)", or with repeats written out,
  "Edits here also show in bars 3, 6 and 7".


NEW IN 0.8.10
-------------
- The playhead is on time at every note: it passes each note at the moment
  it sounds (it used to glide at one speed across the bar and run up to
  80 ms ahead of some hits). Checked against the drums: within 5 ms.
- Bar 1's first beat no longer gets lost on the first play: playback waits
  a moment for the speakers to wake before it starts.
- The editor's header stays put: only the part below it scrolls, with room
  kept for the scrollbar, so opening help or Bar settings never shifts it.
- T steps through the note type (Normal, Accent, Ghost, Flam), or the
  technique on guitar and bass. Shift+T goes back.


NEW IN 0.8.9
------------
- File > Open a shared link: paste a song link from your band chat and it
  opens to play, with Save a copy to keep it (old ChartSmith links work too).
- Punchier kick: more close mic and less room, a harder beater attack, a
  tighter tail, the boxy 300-500 Hz cut, and a beater click that comes
  through on phone and laptop speakers.
- Editor bar trimmed: slimmer hide button, smaller bar arrows, the counter
  shows just the bar (Bar 5), smaller arrows on Bar tools and Bar settings.
- The collapsed editor bar reads EDITOR in the editor's own lettering.


NEW IN 0.8.8
------------
- The Full / Notes / Tab button is the same height as the rest of the bar.


NEW IN 0.8.7
------------
- One Full / Notes / Tab button beside Show replaces the three side-by-side
  buttons. On a guitar or bass it changes that part; on the Full band chart
  it changes every guitar and bass at once (it reads Mixed when they differ).
- Bar tools and Bar settings arrows point up while shut, down while open.


NEW IN 0.8.6
------------
- App settings (gear) > Reset all views to default: zoom, text size, the
  part shown, sheet options, the editor's position and size, and the piano
  roll's display go back to how they start. Your songs, theme, mix,
  auto-save and backups stay as they are. (With auto-save off and unsaved
  changes it asks you to save first.)


NEW IN 0.8.5
------------
- With "Write out repeats" on, the editor's bar counter uses the sheet's
  numbering (e.g. Bar 15 / 17), so it matches what you clicked.
- Slash bars ("keep time") show their slashes on the tab staff when a part
  is shown as tab only, instead of looking empty.
- The example song is now called "Slow Burn (Sample Test)".


NEW IN 0.8.4
------------
- Triplet and sextuplet numbers sit clear below the beams instead of on
  top of them, and all beams in a bar line up at one height.
- The playhead moves at a steady speed through each bar and glides
  through barlines into the next downbeat instead of jumping.


NEW IN 0.8.3
------------
- Drum notation, the way tab sites and most charts write it: every hit on
  one rhythm, notes played together on one stem (hat, snare and kick
  stacked), stems down, flat beams at one height, and plain 8ths beamed in
  fours across each half bar. The old hands-up / feet-down style is still
  there: Sheet settings > Drums > Hands & feet.
- Every bar is numbered.
- Brighter drums: the kit now blends close, overhead and room microphones
  with a little top end.
- Balanced mix: drums, bass, guitars, vocals and keys sit at even levels by
  default (the drums were far too quiet), with a gentle master compressor
  and a limiter instead of the heavy default one.
- The sounds load while the page opens, so the first bar never plays the
  old synth sounds (pressing Play very early waits a moment: "Loading
  sounds…").
- Bar settings: Song tempo is at the top, with − / + in 5 BPM steps.


NEW IN 0.8.2
------------
- Mute and Solo switch each other off, like a mixing desk: Solo while a
  part is muted unmutes it, and Mute while soloing ends the solo. Same for
  each part's M and S in Parts & mix.
- Parts & mix: volume goes up to 200% to push a quiet part over the band,
  and Reset mix puts every part back to normal (nothing muted or soloed).
  The Parts & mix list now opens above the editor instead of under it.
- Switching to another song while one is playing stops it and the Play
  button goes back to Play.
- "Follow at top" is on by default.
- The old ChartSmith address now forwards to https://notationstation.ca/


NEW IN 0.8.1
------------
- Real bass and guitar. Bass parts play a sampled Squier Jazz bass; guitar
  parts play a sampled Epiphone recorded direct, through a built-in amp:
  driven tone clips the whole part together like a real amp (power chords
  growl instead of buzzing note by note), clean tone gets a speaker
  cabinet. Bends, slides, palm mutes and dead notes still work.
  Vocals and keys keep the old synth sounds for now.


NEW IN 0.8.0
------------
- Real drums. Playback uses a sampled acoustic kit (Virtuosity Drums by
  Versilian Studios) with soft, normal and loud recordings of every drum, so
  ghost notes sound like ghost notes and accents crack, and repeated hits
  alternate between takes instead of sounding identical. The open hi-hat is
  cut off by the next closed or foot hat, like a real one.
- The kit loads the first time you press Play (a moment; until then the old
  synth drums fill in).
- Export PDF is an ordinary button, no longer red.


NEW IN 0.7.16
-------------
- Phones: File, Share and app settings open full-width under the app bar
  instead of hanging off the right edge (which shifted the whole page).
- Phones: the editor's "BAR 1 / 12" stays on one line.


NEW IN 0.7.15
-------------
- Notation Station lives at https://notationstation.ca/ now. The old
  addresses forward there, shared song links included.
- "N bars / line" fills the sheet at a readable size whether the editor is
  below or beside it: busy lines tighten a little instead of the whole page
  shrinking, and zooming in never pushes the bars off the sides.


NEW IN 0.7.14
-------------
- New web address: https://jordonhynes.github.io/NotationStation/
  The old ChartSmith address forwards there, shared song links included,
  and songs saved in your browser are still there.
- "N bars / line" layouts are drawn at the normal note size and only shrink
  when the window is too narrow, so wide screens don't stretch the bars.
- The red square sits level with the name.


NEW IN 0.7.13
-------------
- "2–6 bars / line" now holds however narrow the sheet gets (e.g. with the
  editor docked to the side): the sheet scales down instead of wrapping early.
- The header is back to the red square; the logo (thinner staff lines) is
  used for the browser tab and the installed app's icon.


NEW IN 0.7.12
-------------
- The logo's NS is in plain bold letters.
- On phones and tablets, messages ("Muted guitar", "Pasted…") pop up at the
  top of the screen instead of over the player bar, go away sooner, and a
  tap clears them.


NEW IN 0.7.11
-------------
- New name: Notation Station. New logo: a red NS on a staff (in plain bold letters). Your songs, setlists and share links
  carry straight over, and the web address stays the same for now.
- The download's files are now "Notation Station.html" and
  "Open Notation Station (Windows/Mac/Linux)".


NEW IN 0.7.10
-------------
- Keyboard shortcuts are grouped (Move, Drums, Edit, Play & view) with the
  keys in one column and what they do in the next.
- BPM shows a small ▾ so it's clear it opens the speed presets.
- The player bar shows just the bar number (hover for "Bar 3").


NEW IN 0.7.9
------------
- Fixed: new notes in the piano roll were always a 16th. They now get the
  length you picked (the ghost showed it right; the click didn't).
- The ▾ next to BPM is gone: click the word BPM for the speed presets.
- Mute stays "Mute" when it's on and just turns red, like a mixing desk.


NEW IN 0.7.8
------------
- The player bar's BPM number sits centred in its box. When you slow down
  for practice, the % shows in small gold under the number (click it for
  100%) instead of a red chip beside it.
- The BPM ▾ is the same narrow width as Loop and Click's.
- The part pickers (Show, the editor's instrument, scale and key) use the
  same narrow ▾ as every other dropdown.


NEW IN 0.7.7
------------
- The player bar's BPM has its − and + buttons on phones too.


NEW IN 0.7.6
------------
- Two tempos, kept apart. The BPM in the player bar is playback speed: what
  you hear on this device, for practice. It never changes the song, the PDF
  or share links. Its ▾ has 50, 60, 75, 90 and 100%; the red % chip next to
  it means you're slowed down (click it for 100%).
- The song's own tempo (the ♩ = … on the chart) is in Bar settings for bar 1,
  where later bars already set tempo changes. The ▾ menu has a shortcut to it.
- Phones: the player bar's menus open as a panel above the bar, clear of the
  editor.

NEW IN 0.7.5
------------
- Guitar, bass, vocals and keys: note length is a row of note-value buttons
  (whole to 32nd) with dotted and triplet. Hovering the grid shows a ghost of
  the note a click will write, at that length.
- Scale picker for the piano roll: song key, major, minor, harmonic and
  melodic minor, the modes, pentatonics and blues, on any root. Rows outside
  the scale are shaded; Fold hides them (notes already written stay).
- Full screen keeps the editor where you docked it (below or beside),
  tucked away behind the same open button as the normal view.
- ? opens the editor's keyboard shortcuts straight away.
- Editor buttons are all one height, with tighter gaps; docked beside, the
  editor has one scrollbar and Bar settings sits under the grid.

NEW IN 0.7.4
------------
- ChartSmith is now Notation Station. Your songs, setlists and share links carry
  over; the web address stays the same for now.
- The editor's layout button is one toggle: its picture shows where the
  editor goes if you press it.
- The editor bar no longer leaves Bar settings alone on a second line: the
  bar arrows, ?, Bar tools and Bar settings wrap together.

NEW IN 0.7.3
------------
- Bar tools now holds the note type and Used rows too, so the editor shows
  only the grid until you open it.
- Beside / Below is now a pair of small layout icons next to ▾.

NEW IN 0.7.2
------------
- Full screen keeps your sheet settings (layout, zoom, repeats as %, written
  out repeats). A+ / A− there zoom. The settings button (sliders) sits in
  the full-screen bar and opens the same panel over the chart.
- Bar tools is a button again, beside Bar settings: it opens the row of bar
  tools under the note type and Used rows.
- With the editor beside the sheet, ▸ tucks it into a slim tab on the right.
- Solo stays "Solo" and turns yellow while on. App settings is a gear.

NEW IN 0.7.1
------------
- Stage and Full sheet are now one thing: Full screen. It has an Edit button
  that opens the editor over the chart; while it's open, tapping the chart
  picks bars instead of turning pages.
- Phones and tablets: the editor floats over the sheet and can be dragged
  taller; the bar you're editing scrolls into view above it.
- Volume has − / + beside zoom. The settings button is just an icon; theme
  and text size moved to a gear in the top bar.
- Bar tools are always showing, in one row. Slimmer ▾ arrows; the part
  picker matches the buttons.
- On tablets the top bar's buttons go on a second row under the title.
- Practice speed no longer spills into Band & mix on smaller screens.

NEW IN 0.7
----------
- A tidier layout: a slim top row (title, File, Undo/Redo, Share, Export)
  and one player row above the sheet. Everything else is in More. The sheet
  starts about 70 px higher and buttons are smaller with a mouse (touch
  screens keep big ones).
- File holds New, Open, Save, your songs, setlists, auto-save, backups and
  MIDI export. Count-in is in Click ▾; volume is the speaker button.
- Editor help and keyboard shortcuts are behind the ? in the editor bar.
- Phones: the player sits along the bottom of the screen.

NEW IN 0.6.1
------------
- Solo (beside Mute): hear only the part on screen; in the full band view, the
  part in the editor. Click again for the whole band.
- Editor "Beside" (editor bar): the editor goes to the right of the sheet at
  full height, with more of the guitar neck in view. Drag the divider to
  resize; "Below" puts it back.
- Options → Follow at top: while playing, the line being played stays at the
  top of the sheet with what's coming up below it.
- The version number sits beside CHARTHAND in the menu bar.

SHARING WITH THE BAND (new in 0.6)
---------------------------------
- Share (top bar) → Copy link. The whole song is packed inside the link;
  nothing is uploaded anywhere. Paste it in the band chat. Whoever opens it
  gets the chart with playback and stage mode, and "Save a copy to my songs"
  if they want to edit it.
- Full-band links are a few thousand characters: fine for WhatsApp, iMessage,
  Messenger and email. Discord and texts cut long links, so untick parts for a
  short link (drums alone fit anywhere) or use "Send as file".
- Links made from the downloaded copy open the online version.

FULL SCREEN (stage mode, new in 0.6)
------------------------------------
For a phone, tablet or laptop on a music stand: the corners button above the
sheet.
- The chart fills the screen. A+ / A− changes the size (bars per line).
- Play: the sheet follows, each new line moving to the top.
- Live: a count-in, then the sheet scrolls at the song's tempo with no sound,
  for playing along at rehearsal or a gig.
- Turn pages by tapping the right or left of the sheet, or with a Bluetooth
  page-turner pedal (they send arrow / Page Down keys).
- The top strip shows the section you're in and what's next. The screen
  stays on. Esc or ✕ leaves full screen.
- Edit opens the editor over the chart for a quick fix.
- Shared links open in full screen on phones.

SETLISTS (new in 0.6)
---------------------
File → Setlists…: put songs from this browser in running order. Each song
shows its length (repeats included) and the set has a total. "Play on stage"
runs the set: ⏮ ⏭ in the stage bar move between songs, and the end of each
song shows what's next. "Send as file" shares the whole set, songs included;
opening that file adds them all.

EXPORT
------
- Save ▾ → MIDI file: every part, or drums only (for an e-kit module, a DAW
  or a practice app). Repeats are written out; sections become markers.
- Export PDF ▾ → Big print: 2–3 bars per line, for reading on a stand.
- Options → Repeated bars as %: a bar that repeats the one before it is
  drawn as a one-bar repeat. Only the sheet changes, not the song.


IMPORTING GUITAR PRO, MUSICXML AND MIDI
---------------------------------------
Open… also takes Guitar Pro files (.gp, .gpx, .gp5, .gp4, .gp3), MusicXML and
MIDI. Pick which tracks to keep and what each one is.

Guitar Pro is the better choice when you have it (Songsterr can export it):
it is the written score, so rhythms, ties, repeats, 1st/2nd endings, section
names, tunings, lyrics, ghost notes, accents, flams, slides, bends, hammer-ons,
palm mutes and dead notes all come across as written. A pick-up bar becomes a
full bar with rests first. Harmonics are left out.

MIDI is a recording, not a score: rhythms are snapped to the closest grid and
there are no repeats, so check the chart afterwards. Songsterr MIDI files keep
their pick-up bars and section names. Ghost
notes come from soft hits, flams from doubled hits, and slides, bends and dead
notes are guessed from the guitar and bass parts.

LYRICS: one word or syllable per note; split words with a hyphen (an- gels).
Use _ for a note that holds the last syllable.


KEYBOARD
--------
Space            play / stop
→ ←  PgDn PgUp    next / previous page (stage mode)
M                mute / unmute the part on screen
Shift ← →        previous / next bar
← → ↑ ↓          move the grid cursor;  Enter toggles the cell
K S H O P        kick, snare, hi-hat, open hat, hat foot
R B C Y X        ride, bell, crash, china, cross-stick
1 2 3            high tom, mid tom, floor tom
N A G F          normal, accent, ghost, flam
Delete           clear the selected notes (or the cursor column)
Ctrl C / V / D   copy, paste, duplicate
Ctrl Z / Ctrl Shift Z   undo / redo
- / +            zoom the sheet


TESTING — WHAT TO SEND BACK
-------------------------------
Thanks for trying it. The most useful reports are:
- A bar that's written wrong: the song, the bar number, the part, and what
  it should be (a phone photo of the real chart is perfect). Send the file
  you imported too if you can.
- Anything that was confusing the first time you tried it.
- What you'd want before using it at a real rehearsal.
Known limits: guitar notes can show on a different string than the original
tab; harmonics are left out; the sound is a simple synth.


Licenses for the libraries and fonts Notation Station uses are in
THIRD-PARTY-NOTICES.txt.

# Playing

[Back to the README](../README.md)

What the window, its browser and the command line can do. The keys are in the [README](../README.md#play).

- [The window](#the-window)
- [The list](#the-list)
- [Audiobooks and chapters](#audiobooks-and-chapters)
- [The browser](#the-browser)
- [Playlists](#playlists)
- [On the command line](#on-the-command-line)
- [What it remembers](#what-it-remembers)

## The window

`./bloodamp --window FILE or FOLDER...` opens a window instead, with a spectrum and the list of songs. The keys are the same. Click a song to play it, drag the two sliders, and scroll over the volume to change it. The window stays open when the list is over.

Labels below a song's title say what its file is: its kind, how many bits a number has if nothing was left out, how many numbers and bits there are for each second, and its channels. `Hi-Res` is for 24 bits and more at over 48 kHz. Covers and other things in the file that aren't sound don't count. A small window only shows those it has room for.

A song's cover is beside its title, and on a Mac it's also behind everything, soft and dark. It's the one in the file, in FLAC, MP3, M4A, WAV, Ogg Vorbis and Opus. If there's none, it's a picture in the same folder called `cover`, `folder`, `front`, `album` or `albumart`, as `.jpg`, `.jpeg` or `.png`. Nothing is looked up on the web.

Songs with the same sample rate and number of channels follow each other without a gap. Others have a short pause between them.

`i` says which version this is, and which versions of its packages it's made with: Cannula, Angiogram, Korotkoff and Ferritin. On a Mac that's also About Bloodamp in the menu bar. A click on one of the three in gold opens its page on GitHub in your web browser, on Linux with `xdg-open`. A click on the drop above them swaps the gold for red, and back.

Under WSL, dropping needs a program on the Linux side: Microsoft says that WSL doesn't pass drags from Windows on to Linux windows. The Windows version takes them from Explorer, and the macOS one from Finder.

## The list

The button with two arrows that cross, or `r`, shuffles the list. What's playing goes to the top, and the others follow in the order that's shown, each of them once. Another click puts the list back in the order it had. What's added while it's shuffled is mixed, too, and comes after the rest. It's always off when Bloodamp starts.

With the mouse on a song, there are two buttons at the end of its row. The plus adds it to a [playlist](#playlists), and the cross takes it out of the list. The file stays where it is. If it's the one that's playing, the next one begins.

## Audiobooks and chapters

An audiobook (.m4b) goes on where you stopped, and so does other sound that lasts half an hour or more. `0` goes to its start. Your place is kept from half a minute in until half a minute before the end, for the last 100 of them. Films, and what's on the web, begin at the start.

If there are chapters in the file, a button beside the folder button lists them, and a click on one goes there. There's a gap in the time bar where each starts, if there's room, and the one you're in is named beside the controls. `]` and `[` go to the next and the previous one. So do `n`, `b` and the two buttons beside Pause, and past the last chapter they go on to the next file. In films, chapters are in the same menu as the sound and the subtitles, and only `]` and `[` go through them. They're read from MP4 and Matroska files.

## The browser

The folder button, or `o`, opens a browser inside the window. Click through the folders and pick a file, or play all the files in a folder at once. The arrow keys, Page Up and Down, Enter and Backspace work there too, a letter goes to the next name that starts with it, and Esc closes it. Files and folders can also be dropped on the window from other programs. Either way they're added to the list, and the first of them plays. Without a file or folder, `./bloodamp --window` starts in the browser.

The star at the end of the path, or `*`, makes the folder in view a favorite, and takes that back. Favorites are the first buttons at the top, as many as there's room for. On a Mac, Cloud is there too if there are any cloud drives, such as iCloud Drive, OneDrive, Google Drive and Dropbox. A file that's only in the cloud is fetched when it's played, which can take a while. Everything else goes on meanwhile. With nothing playing, the browser opens in the folder that you were in the last time.

The browser remembers what was in the last 40 folders until Bloodamp is closed, so going back to one takes no time, even on another computer. The round arrow beside the star, or F5, reads the folder in view again. One that was read more than five minutes ago is read again by itself, and stays in view until that's done.

At the top of the browser is a box for a web address, which `u` goes to directly. It takes the path of a folder too, and goes there, or of a file, and plays it. That can start with `~` for your own folder, or at the folder in view, as `Films/Old` or `..` do. A copied address can be pasted anywhere in the window with Ctrl+V, or Command+V on a Mac, and it plays. On Linux and macOS a link can also be dropped on the window.

## Playlists

`p` saves the list as a playlist, in the folder you go to and under the name you type. On a Mac that's also Save Playlist in the File menu. Songs in the same folder or below it are written without the rest of their path, so the folder can be moved with the playlist in it. A playlist opens like any other file, and its songs are added to the list.

With the name of a playlist that's there already, or after a click on it, there are two buttons: one adds the list to the end of it, without the songs that it has, and the other replaces it. To change a playlist, open it with nothing else in the list, take songs out or add some, and press `p`: its name is filled in. Its file only changes once it's saved.

The plus on a song asks which playlist that goes in. A click on one is enough, or type a name at the top for a new one. Songs can be added to M3U playlists, but not to PLS. The folder that the last playlist was in is where this begins the next time.

In Apple's Music, File > Library has what exports the XML that Bloodamp reads. Songs that are only in the cloud are left out, and those from Apple Music that are locked can't be played.

## On the command line

`--volume` and `--start` set how loud and where it begins, `--chip` says [whose video chip](films.md#the-video-chip) to use, `--info` shows what files are, and `--wav OUT` decodes a song to a file, of up to 4 GB. `--help` lists them.

## What it remembers

The volume, the video chip you chose, whether the statistics are shown, gold or red in `i`, your favorite folders, the last one in the browser, the last one with a playlist and your place in audiobooks are there again the next time. `--volume` and `--chip` only count for that one time. They're in a text file, which you can change while Bloodamp isn't running, or delete to begin anew:

- Linux: `~/.config/bloodamp/settings.txt`, or in `$XDG_CONFIG_HOME`
- macOS: `~/Library/Application Support/Bloodamp/settings.txt`
- Windows: `%APPDATA%\Bloodamp\settings.txt`

# Pictures and clip

Make them with a script that stays in the project, so that the next update can make them again.

| What you show | How |
|---|---|
| A web page | `record.mjs`, below |
| A terminal, or an agent in a terminal | `demo.tape`, see [A terminal](#a-terminal) |
| A device | Frames from the code that draws the screen, or a film of the real device made by the user. Say in the README which one it is. |
| Something you cannot record, such as a long agent session | `animate.mjs`, see [An animated diagram](#an-animated-diagram) |
| How the parts work together | An animated diagram, or a still one as a light and dark pair. Keep its source file in the repo. |

## Files

Put everything in `docs/showcase/`, or where the project already keeps such files:

- `<screen>-light.png` and `<screen>-dark.png`: 1200 × 760, at 2x
- `<flow>.gif`: 390 px wide for a phone, recorded at 800 to 1000 px for a computer or a terminal, and shown with `width="800"`
- `record.mjs`: the script
- `README.md`: only when there is sample content by other people. Write its source, author, and license.

## Make them

1. Copy [assets/record.mjs](../assets/record.mjs) into the folder. Set `SCREEN` and `FLOW`, and fill in `prepare` and `play`. Leave the rest as it is.
2. Use sample content that looks real. Never use real user data, keys, or private photos. Use photos only with a license that allows it, such as CC0, and remove location data.
3. Record the local build of the code that the README describes.
4. If the project already has Playwright, use it. If not, install `playwright` with the project's own package manager, without a change to its package files (`npm install --no-save playwright` in an npm project or one with no packages), then run `npx playwright install chromium`.
5. Run `node docs/showcase/record.mjs <address>`. It needs `ffmpeg`.
6. Open every file and look at it. Take a few frames from the clip and check that the text is readable, the finger is on the right button, and each step can be seen.

## A good clip

- Show the main task from start to result, and end on the benefit, not on a setting. See "Open with the product showcase" in SKILL.md.
- A caption of 3 to 9 words above the screen can carry the story. Change it with each step, and leave time to read it.
- When the result is outside the app, such as on a lock screen, draw it with the project's own code, and say in the README what the clip leaves out. Something must change in the first 2 seconds. Do not start with a title or a loading screen.
- Stop for 1 to 2 seconds after each result, so that people can read it.
- End on a screen like the first one, so that the loop has no hard jump. A terminal clip ends on its result: hold it for 2 seconds or more.
- Aim for 10 to 15 seconds and less than 3 MB. If it is larger, cut steps first, then use 12 frames a second. A scene full of detail, such as a map or photos, can be 5 times smaller as an animated WebP. GitHub plays it too.
- Close first-use tips and messages before you record.

## A terminal

1. Copy [assets/demo.tape](../assets/demo.tape) into `docs/showcase/`. Change the commands and the size.
2. Run `vhs docs/showcase/demo.tape` from the root of the project. It needs [VHS](https://github.com/charmbracelet/vhs) (`brew install vhs`).
3. Use sample files. Check that no home path, user name, host name, or key is on the screen.

VHS runs the commands for real, so use no command that changes data or costs money. An agent gives a different answer each time and can take minutes. For an agent, put the prompt and a part of the real result in the text, and make a clip only when the session takes less than a minute.

## An animated diagram

1. Copy [assets/animate.mjs](../assets/animate.mjs) into `docs/showcase/`, and write the diagram as one HTML page beside it.
2. The page sets `window.clip = { width: 960, height: 540, seconds: 14 }` and draws the whole picture for second `t` in `window.render(t)`. Use no timers and no CSS animation.
3. Run `node docs/showcase/animate.mjs docs/showcase/<name>.html docs/showcase/<name>.gif`.

- Show an example that a visitor knows: what they type, what happens, what they get. Boxes with arrows that blink are not enough.
- Keep the text at 18 px or more on a page 960 px wide, because GitHub shows the GIF smaller.
- Use a real input and its real output where you can, and only steps that the project does.
- [wiki.html](https://github.com/pasaweez/loam/blob/main/docs/showcase/wiki.html) in loam is an example.

## Why the script stops the clock

The page's clock stands still between two pictures, so a slow computer makes the same smooth clip. Playwright's fake clock does not move CSS or `element.animate()` animations, so the script moves them by hand.

This does not work for video, for WebGL that reads the real time, or for an app that waits for a server or a worker. For those, record the live page with `Page.startScreencast` from the Chrome DevTools Protocol and give each frame its own duration in ffmpeg's `concat` list.

## Put them in the README

The showcase comes first, above the first `##` heading. The still picture goes lower.

```html
<p align="center">
  <a href="https://app.example.com"><img src="docs/showcase/flow.gif" width="300" alt="On a phone: the first step, the second step, and the result."></a>
</p>

<a href="https://app.example.com">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/showcase/editor-dark.png">
    <img src="docs/showcase/editor-light.png" alt="What the picture shows.">
  </picture>
</a>
```

Use a GIF or an animated WebP. GitHub does not play an MP4 file that is in the repo. Put the moving file in the `img` tag itself, not only in a `<source>`: a page that shows the README elsewhere may drop the `<source>` tags.

If the app has no dark mode, use one picture and no `<picture>` tag.

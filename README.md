# doorsign-themes

Theme pack for [netbook-onair-sign](https://github.com/bniels48/netbook-onair-sign), the old-netbook ON AIR and weather sign.

<table><tr>
<td width="20%"><img src="themes/aero-seven/preview.png" width="160" alt="Aero Seven"><br><b>Aero Seven</b></td>
<td width="20%"><img src="themes/blades/preview.png" width="160" alt="Blades"><br><b>Blades</b></td>
<td width="20%"><img src="themes/bliss-desktop/preview.png" width="160" alt="Rolling Hills"><br><b>Rolling Hills</b></td>
<td width="20%"><img src="themes/glass-27/preview.png" width="160" alt="Glass 27"><br><b>Glass 27</b></td>
<td width="20%"><img src="themes/material-you/preview.png" width="160" alt="Tonal"><br><b>Tonal</b></td></tr><tr>
<td width="20%"><img src="themes/material-you-dark/preview.png" width="160" alt="Tonal Dark"><br><b>Tonal Dark</b></td>
<td width="20%"><img src="themes/metro-player/preview.png" width="160" alt="Metro Player"><br><b>Metro Player</b></td>
<td width="20%"><img src="themes/minimal/preview.png" width="160" alt="Ultra Minimal"><br><b>Ultra Minimal</b></td>
<td width="20%"><img src="themes/minimal-max/preview.png" width="160" alt="Minimal Max"><br><b>Minimal Max</b></td>
<td width="20%"><img src="themes/one-9/preview.png" width="160" alt="One 9"><br><b>One 9</b></td></tr><tr>
<td width="20%"><img src="themes/one-9-dark/preview.png" width="160" alt="One 9 Dark"><br><b>One 9 Dark</b></td>
<td width="20%"><img src="themes/skeuo-6/preview.png" width="160" alt="Skeuo 6"><br><b>Skeuo 6</b></td>
<td width="20%"><img src="themes/wiz/preview.png" width="160" alt="Wiz"><br><b>Wiz</b></td>
</tr></table>

- **Aero Seven** (`aero-seven`): Frosted glass window frames, soft blue light rays and a see-through taskbar. In the spirit of Windows 7.
- **Blades** (`blades`): Silver blades around a glass panel. The open blade follows the day and colors the whole panel (blue morning, green midday, yellow evening, orange night, purple late night), and the red On Air blade opens when a message goes up. In the spirit of the original Xbox 360 dashboard.
- **Rolling Hills** (`bliss-desktop`): Blue title bars, cream windows and a green button on the taskbar, over a hill on a sunny day. In the spirit of Windows XP.
- **Glass 27** (`glass-27`): Floating panes of tinted glass with bright edges over a colorful sky. In the spirit of iOS 27.
- **Tonal** (`material-you`): Soft tonal shapes that take their color from the weather, with bold rounded type. In the spirit of Material Design.
- **Tonal Dark** (`material-you-dark`): Tonal's dark mode, still taking its color from the weather. In the spirit of Material Design.
- **Metro Player** (`metro-player`): Oversized lowercase type and flat color tiles on black, like a pocket music player from 2009. In the spirit of Zune and Metro.
- **Ultra Minimal** (`minimal`): Black, white and nothing else. Just the temperature, the day ahead and the week.
- **Minimal Max** (`minimal-max`): The built-in layout with everything on it, in Ultra Minimal's black, white and thin type.
- **One 9** (`one-9`): Bright, roomy cards with squarer corners on a soft gradient, going dark on clear nights. In the spirit of One UI 9.
- **One 9 Dark** (`one-9-dark`): One 9 with the lights off, day and night: charcoal cards over deep blue. In the spirit of One UI 9 dark mode.
- **Skeuo 6** (`skeuo-6`): Early-2010s phone realism: dark linen, glossy bars, a legal pad, stitched leather and grouped tables. In the spirit of iOS 6.
- **Wiz** (`wiz`): Glossy icon tiles, water ripples and glowing cyan lines, like a big-screen phone from 2012. In the spirit of TouchWiz.

These are fan-made tributes. All artwork is original, there are no logos or stock wallpapers, and nothing here is affiliated with or endorsed by Apple, Google, Microsoft or Samsung.

## Use them

The sign already knows this repository: open `http://doorsign.local/themes`, tap **Install**, then **Use**. To add someone else's pack, paste its `owner/repository` at the bottom of that page.

## Make your own pack

1. Make a public GitHub repository laid out like this one:

   ```
   pack.json                 { "name": "My themes" }
   index.json                written by the tool, never by hand
   tools/build_index.py      copy it from here
   themes/my-theme/
       theme.json
       theme.css
       preview.png           optional, 600x1024 or the same shape
       anything.woff2        optional fonts and pictures (png, jpg, webp, svg, woff2)
   ```

2. `theme.json`:

   ```json
   { "id": "my-theme", "name": "My Theme", "author": "me", "version": "1.0", "description": "One line.",
     "options": { "wallpaper": true, "icons": "flat" } }
   ```

   `id` is the folder name. `wallpaper` keeps the animated weather background running. `icons` is `flat`, `glossy` or `line`.

3. Run `python3 tools/build_index.py`, commit and push. Run it again after every change, or the sign will refuse the files because they no longer match the index.

### What a theme can change

`theme.css` is loaded after the sign's own styles, so override whatever you like. The useful hooks:

| Selector | What it is |
|---|---|
| `#wx` | The whole weather screen, a flex column (use `order` to move blocks). Also has a class for the weather: `t-clear-day`, `t-clear-night`, `t-cloud`, `t-rain`, `t-snow`, `t-sleet`, `t-storm`, `t-fog`, `t-dawn`, `t-dusk` |
| `body.tod-morning`, `.tod-midday`, `.tod-evening`, `.tod-night`, `.tod-late` | The time of day: from 5 AM, 11 AM, 5 PM, 9 PM and midnight |
| `#wxTop` | Place and clock (`#wxPlace`, `#wxTime`) |
| `#wxHead` | Current conditions: `#wxCond`, `#wxIcon`, `#wxTemp`, `#wxFeels` (feels like, wind, pressure), `#wxHL` (high and low) |
| `#wxSum` | Summary text and `.gear` chips |
| `#wxSky` | `.skycard.suncard`, the moon `.skycard`, `#wxAur` |
| `#wxHours`, `#wxDays` | Hour strip (`.hr`) and week (`.day`) |
| `#frame`, `.strip` | The pulsing red frame around the weather when someone is live or a message is up, and its text along the top and bottom. `body.live #wx` is the weather inside it (already scaled to fit: set corners and shadows, not size) |
| `#stage`, `#bigmsg`, `#idle` | The middle of the screen when there's no weather to show |

Variables: `--red`, `--red-dim` (pulsing border), `--idle`, `--pop` (chance of rain), `--up`, `--down` (pressure), `--aur-r`, `--aur-y`, `--aur-g` (set these on `#wx`), and the icon colors `--ic-sun`, `--ic-moon`, `--ic-cloud`, `--ic-wet`, `--ic-dark`, `--ic-rain`, `--ic-snow`, `--ic-bolt`, `--ic-hot`, `--ic-gust`, `--ic-ink`, `--ic-edge` (outline).

### Ground rules

- **Keep On Air obvious.** Someone glancing at the sign has to know not to walk in, so keep the frame red and its text big.
- **No scripts and nothing from other servers.** The sign refuses `@import` and any `url()` that isn't a file in the theme's folder or a `data:` image.
- **Limits:** 16 files, 1 MB each, 3 MB in total, 128 KB of CSS.
- **Be kind to the hardware.** It's a single-core Atom drawing everything in software. Gradients and shadows are fine because they're only drawn when something changes. Avoid `backdrop-filter`, large blurs and anything that keeps animating. A short one-time move when a message goes up is fine (see Blades).
- The screen is 600x1024. Test with a long place name, "Thunderstorm with hail", a temperature like -28 and a three-line summary.

## License

Themes: [PolyForm Noncommercial 1.0.0](LICENSE.md), the same as the sign. The bundled fonts (Arimo, Inter, Nunito Sans, Open Sans, Roboto, Selawik) keep their own open licenses, in [`licenses/`](licenses).

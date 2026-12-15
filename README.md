# Life / Execution

Approved Classic Seven Decades, v1.0. A self-contained, responsive life calendar and daily execution dashboard. Read the master project brief at the top of `index.html` before editing. The file is the only application and contains all personal settings and design history relevant to this project.

## Privacy before publishing

The HTML source contains the date of birth, business goals and personal timeline. GitHub Pages is normally public, even if the repository is private. Use the local file instead if you do not want this information online; the dashboard and PNG downloads work without GitHub. Avoid uploading other personal information.

## Option A: local or simple website

Open `index.html` in Chrome, Safari or another modern browser. It calculates the current date in Asia/Kolkata on every load and updates while open. The three wallpaper buttons render device-specific previews; Download PNG exports the current day's wallpaper without needing an external API. To publish only the page, create a GitHub repository named `life-dashboard`, upload `index.html` to `main`, choose Settings > Pages > Deploy from a branch > main / (root). No workflow is needed for the live dashboard or manual downloads.

## Option B: publish website and daily images together (recommended for automatic native wallpapers)

1. Create a GitHub repository named `life-dashboard`, default branch `main`.
2. Extract this archive, then upload `index.html`, `README.md`, `scripts/render_wallpapers.py`, and `.github/workflows/daily-wallpapers.yml` to the repository root, keeping their paths. If the upload UI omits the hidden `.github` folder, use Add file > Create new file with that exact path and paste its content, or use Git locally. Do not upload the ZIP as a single file.
3. Go to Settings > Pages > Build and deployment > Source > GitHub Actions.
4. Go to Actions > Publish dashboard and daily wallpapers > Run workflow > main. Allow Actions if GitHub requests it. Wait for a successful deploy and open the actual Pages URL shown in Settings > Pages.
5. The scheduled workflow rebuilds the three image files around 00:47 IST every day and also when you push to `main`. Schedules can be delayed, and GitHub can disable scheduled workflows in public repositories after 60 days of no repository activity. Check Actions and re-enable if needed. The website itself always computes the current date, even if an image build is delayed.

For a conventional project site, replace YOUR-USERNAME with your actual GitHub username in this example:

- Live dashboard: `https://YOUR-USERNAME.github.io/life-dashboard/`
- Forced mobile dashboard: `https://YOUR-USERNAME.github.io/life-dashboard/?view=mobile`
- Mac wallpaper preview: `https://YOUR-USERNAME.github.io/life-dashboard/?view=mac-wallpaper`
- External desktop wallpaper preview: `https://YOUR-USERNAME.github.io/life-dashboard/?view=desktop-wallpaper`
- Phone wallpaper preview: `https://YOUR-USERNAME.github.io/life-dashboard/?view=phone-wallpaper`
- Mac daily image: `https://YOUR-USERNAME.github.io/life-dashboard/wallpapers/mac.png`
- Desktop daily image: `https://YOUR-USERNAME.github.io/life-dashboard/wallpapers/desktop.png`
- Phone daily image: `https://YOUR-USERNAME.github.io/life-dashboard/wallpapers/phone.png`
- Generated-date metadata: `https://YOUR-USERNAME.github.io/life-dashboard/wallpapers/status.json`

Always use the actual Pages base URL displayed by GitHub (custom domains or organization settings can differ). The `/wallpapers/` URLs exist only after the automation workflow deploys, not under simple branch publishing.

## Set the wallpaper on your devices

The browser dashboard is live. A native wallpaper is a static PNG; it changes only when the operating system fetches and applies a new one.

**Mac:** manually download the Mac PNG (2880 x 1800) and choose System Settings > Wallpaper > Add Photo / Choose File. On macOS 26 or newer, create a Shortcut that uses Get Contents of URL with the published `wallpapers/mac.png`, then the wallpaper-setting action if offered by your OS. Test manually, approve any permissions, then add a Time of Day automation (e.g., 07:00) and allow automatic execution. On older macOS, Shortcuts may need a launchd/Calendar trigger or a wallpaper utility; do not assume the automation is available. For a 16:9 external screen, use `wallpapers/desktop.png` (3840 x 2160). Depending on macOS and display settings, a shortcut may apply to all Spaces rather than just one monitor.

**iPhone:** create or select a Photo lock screen. In Shortcuts, create a shortcut with URL (`.../wallpapers/phone.png`), Get Contents of URL, Set Wallpaper Photo (choose the existing lock/home screen). Turn off preview/prompt if offered and test once manually. Add Time of Day automation at 07:00, daily, Run Immediately. Choose lock screen or home screen; the portrait layout reserves clock and bottom-control space, but crop/widgets depend on the phone model. You can add a current-date query parameter to avoid cached images. Test permission prompts and whether it runs while locked.

**Android:** manually download and set the phone PNG, or use a compatible automation app (such as Tasker) to fetch the image and apply it daily. Exact actions/permissions depend on model and Android version. The same stable PNG URL is used.

**Windows desktop:** manually use the 16:9 PNG as the wallpaper. A Task Scheduler job or compatible wallpaper automation tool can fetch the daily PNG and apply it. If an external monitor is connected to the Mac, use the Mac instructions and 16:9 image instead.

Wallpapers are preset 16:10, 16:9 and tall-phone sizes. Change `CONFIG.wallpaper` dimensions in index.html if a different output resolution is needed; for nonmatching aspect ratios update the logical layout as well. Native automation has not been installed or tested on your own devices. The GitHub workflow also needs its first successful deployment. The HTML and PNG generator can be used independently of the automation.

## Future LLM edits

Give the LLM `index.html` and ask: "Read the embedded master project context first. Keep the approved design, personal configuration, inclusive countdown rules, live IST calculation, responsive layout and wallpaper export API. Make only the requested changes. Update the version history and return the complete replacement index.html." Replace that file in the repository; the push triggers new daily images without editing the automation.

## Local renderer (optional)

With Python installed, run `python -m pip install playwright`, `python -m playwright install chromium`, and `python scripts/render_wallpapers.py`. Output is `_site/index.html` and `_site/wallpapers/{mac,desktop,phone}.png`, plus status.json. The renderer uses the same live JS and requires no external page request. The website itself requires no Python, browser installation or build step.

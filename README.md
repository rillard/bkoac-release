# Bandit Kings of Ancient China

A turn-based strategy game inspired by the classic Bandit Kings of Ancient
China. Lead a band of outlaws, recruit heroes, swear brotherhood, and build a
stronghold. Manage your lands and supplies, command armies in tactical battles,
and grow your reputation until you can challenge Gao Qiu.

Choose between the **Original look** and **New look** when you launch the game.
The screenshots below show the New look.

![Yang Zhi in Da Yuan Fu, with the campaign map spread across a wooden desk](docs/images/campaign.png)

![Shi Jin’s turn at He Zhong Fu, with troops and castles on a hex map divided by rivers](docs/images/battle.png)

## Download and install

[Version 0.1.6](https://github.com/rillard/bkoac-release/releases/tag/v0.1.6) brings
the same campaign controls to local and LAN play. Both packages include
Python and Pygame. For LAN games, install the same version on both computers.
Keep your previous version to finish LAN matches saved with that build.

| Your computer | v0.1.6 download | Installation |
| --- | --- | --- |
| macOS — Apple Silicon (M-series) | [Download DMG](https://github.com/rillard/bkoac-release/releases/download/v0.1.6/BKOAC-macOS-arm64.dmg) · [SHA-256](https://github.com/rillard/bkoac-release/releases/download/v0.1.6/BKOAC-macOS-arm64.dmg.sha256) | Open the DMG, drag **Bandit Kings of Ancient China** into **Applications**, then open it from there. |
| Windows — 64-bit (x64) | [Download ZIP](https://github.com/rillard/bkoac-release/releases/download/v0.1.6/BKOAC-Windows-x64.zip) · [SHA-256](https://github.com/rillard/bkoac-release/releases/download/v0.1.6/BKOAC-Windows-x64.zip.sha256) | Extract the entire ZIP, open the **Bandit Kings of Ancient China** folder, and run **Bandit Kings of Ancient China.exe**. Keep the executable and its support files together. |

[Latest release](https://github.com/rillard/bkoac-release/releases/latest) · [All releases](https://github.com/rillard/bkoac-release/releases)

## How to play

If you start in exile, use **Flee** to move to an adjacent prefecture and
**Settle** when you reach empty land. Your party’s gold and food become your
stronghold’s supplies. **Cultivate Farms** improves your farms, **Give Food**
builds local support, and **Train** prepares your troops for battle.

## Report a problem

[Report a bug](https://github.com/rillard/bkoac-release/issues/new) with your game
version, operating system, what happened, and what you expected. Include a
screenshot or game recording if it helps explain the problem.

## Release builds

The [release workflow](https://github.com/rillard/bkoac-release/actions/workflows/release.yml)
tests the game on Linux, macOS and Windows. It also runs a recorded game in
each packaged desktop build to check that the installed game can play it back.
[View the v0.1.6 build results](https://github.com/rillard/bkoac-release/actions/runs/49129698820).

Maintainers can select **Run workflow** on `main` and enter a version tag from
the private source repository. With the draft option selected, a successful run
attaches both packages and their checksums to a draft. Publishing that draft
updates the latest release. Update the versioned download and build links
above for each published release. To verify the current source without creating a
release, enter `main` and clear the draft option.

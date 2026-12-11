# Bandit Kings of Ancient China

A turn-based strategy game inspired by the classic Bandit Kings of Ancient
China. Lead a band of outlaws, recruit heroes, swear brotherhood, and build a
stronghold. Manage your lands and supplies, command armies in tactical battles,
and grow your reputation until you can challenge Gao Qiu.

Choose between the **Original look** and **New look** when you launch the game.
These screenshots preview the New look in the [December 11 verified build](https://github.com/rillard/bkoac-release/actions/runs/48757564019). For the published version, see [Releases](https://github.com/rillard/bkoac-release/releases/latest).

![Yang Zhi in Da Yuan Fu, with the campaign map spread across a wooden desk](docs/images/campaign.png)

![Shi Jin’s turn at He Zhong Fu, with troops and castles on a hex map divided by rivers](docs/images/battle.png)

## Download and install

The links below download the latest published version. Both packages include
Python and Pygame. Each download has a matching SHA-256 checksum on the
[release page](https://github.com/rillard/bkoac-release/releases/latest).

| Your computer | Latest download | Installation |
| --- | --- | --- |
| macOS — Apple Silicon (M-series) | [Download DMG](https://github.com/rillard/bkoac-release/releases/latest/download/BKOAC-macOS-arm64.dmg) | Open the DMG, drag **Bandit Kings of Ancient China** into **Applications**, then open it from there. |
| Windows — 64-bit (x64) | [Download ZIP](https://github.com/rillard/bkoac-release/releases/latest/download/BKOAC-Windows-x64.zip) | Extract the entire ZIP, open the **Bandit Kings of Ancient China** folder, and run **Bandit Kings of Ancient China.exe**. Keep the executable and its support files together. |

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

Maintainers can select **Run workflow** on `main` and enter a version tag from
the private source repository. With the draft option selected, a successful run
attaches both packages and their checksums to a draft. Publishing that draft
updates the player downloads. To verify the current source without creating a
release, enter `main` and clear the draft option.

# Troubleshooting

A method for any technical problem: an error, a crash, a broken render, a file that won't open, something that looks wrong, something that's slow.

## 1. Get the facts

Ask for whatever is missing (group it, most important first):
- **The exact error message**, copied as text or as a screenshot. Paraphrases lose the detail that matters.
- **Program, version and operating system.** Plus hardware (GPU, RAM, storage) for performance, render and playback problems.
- **What they were doing** when it happened, and the steps to reproduce it.
- **What changed** recently: an update, a new plugin, a new file, a moved folder, a new machine, a new driver.
- **Does it happen every time?** In every file, or only in this one? Only on this machine?

## 2. Understand before fixing

- **Read the error literally.** Many messages say exactly what's wrong (a missing file, a path, a codec, memory). If you don't know what a specific message means, search it in the official documentation or the vendor's forums before interpreting it, and say if you couldn't verify it.
- **Reproduce mentally**: what sequence would produce this symptom?
- **Isolate**: does it happen in a new, empty file? With plugins disabled? With a different file or a different machine? Each answer cuts the possible causes in half.

## 3. Most likely causes first

Check the common causes before the rare ones. Across creative software, problems most often come from:
- **Missing or moved files** (media offline, missing textures, missing fonts, broken links).
- **Versions and compatibility** (file made in a newer version, unsupported codec, plugin not updated, driver not updated or a buggy new driver).
- **Settings that don't match** (frame rate, resolution, color space, sample rate, units, scale).
- **Resources** (not enough RAM, VRAM, disk space or cache space; storage too slow).
- **Corrupted caches or preferences.**
- **Permissions and paths** (no write access, special characters or very long paths, cloud-synced folders locking files).

## 4. Fix one thing at a time

- Propose the **least destructive** fix first.
- **Before anything that can lose work** (resetting preferences, clearing caches, converting files, overwriting), tell them to back up and explain why.
- Change **one thing at a time** and test after each change. Otherwise, when it works, nobody knows what fixed it, and when it breaks, nobody knows why.
- Explain **why each fix might work**, so they learn what the symptom means.

## 5. Verify and prevent

- Say how to confirm it's fixed.
- Explain how to avoid it next time (a setting, a habit, a pipeline change; see [pipeline.md](pipeline.md)).

## When to escalate

If the cause can't be found or the fix is beyond the user's control:
- Point to the vendor's official support, bug tracker or community forum.
- Help them write a good bug report: version, OS, hardware, steps to reproduce, expected and actual result, error text, a sample file if possible.
- Offer a realistic workaround to keep the project moving in the meantime.

## Recovering lost work

If work may be lost, act fast and carefully:
- **Don't save over anything** until you've checked for recovery options.
- Look for the program's auto-save, backup and recovery files (their location depends on the program and version: verify), the operating system's file history, and the cloud service's version history.
- Make a copy of whatever remains before trying to repair it.

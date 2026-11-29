# dotnet-api-notes

What the public API of a .NET package really is, version by version, read from the package itself.

Documentation lags packages. On 2026-11-29 the Microsoft Learn pages for System.CommandLine were 181 to
465 days older than System.CommandLine 3.0.0, and the newest entry in GitHub's release list of
`dotnet/roslyn` was from June 2022. So these notes take the newest stable version listed on nuget.org as the source of truth, read its
assemblies with [RefTrace](https://github.com/ANcpLua/RefTrace) (`ref api`), and keep the result as text
that a pull request changes whenever a new version appears.

## What each package folder holds

`packages/<PackageId>/`:

| File | Content |
| --- | --- |
| `sourceapi.md` | The declared public and protected API of the newest listed stable version: one declaration per line, in a fixed order. |
| `CHANGES.md` | One section per tracked version, newest first: the types and members added, removed or changed since the version before, with the publish date. |
| `microsoftlearnmcpdocumentation.md` | The Microsoft Learn pages for the package: when each was last updated relative to the version, and the names in its code samples that the package no longer has. |
| `names.json` | For each type and member name, the newest tracked version that has it. The script uses it to find retired names. |

To learn what is new since your training data, read the sections of `CHANGES.md` published after your
training cutoff.

## How it stays current

`.github/workflows/update.yml` runs every day. It asks nuget.org for the newest listed stable version of
each package in [`watch.json`](watch.json) and reads the Learn pages again. When a file changes, it opens
a pull request from the branch `notes/update` and merges it right away, so `main` always holds the newest
version. The pull request is the record of what changed and when; GitHub notifies the repository's
watchers of it. Nothing waits for a person, because the notes are generated from the package.

GitHub pauses scheduled workflows in a repository without activity for 60 days; a merged pull request
counts as activity. `gh workflow run update.yml` starts a run by hand.

## Follow another package

Add an entry to `watch.json` and run the script:

```json
{
  "id": "Some.Package",
  "history": ["1.0.0", "2.0.0"],
  "learn": ["https://learn.microsoft.com/en-us/dotnet/..."]
}
```

- `history` lists older versions, oldest first, that the first run walks through. They give `CHANGES.md`
  its older sections and tell the script which names were retired. Later versions are added as they appear.
- `learn` lists the Microsoft Learn pages to compare. Leave it empty when there are none.
- `prerelease: true` follows the newest listed version even when it is a prerelease. `source` names
  another NuGet V3 service index than nuget.org.

```sh
dotnet tool restore
python3 scripts/update.py --package Some.Package
```

## What the notes do and don't establish

- The API is what the assemblies' metadata declares in one framework folder of the package: the newest
  .NET, unless the package only has others. It says nothing about behavior.
- A changed signature appears as one removed and one added member.
- Only the newest stable line is followed. A servicing release of an older major version is not tracked.
- The Learn comparison is mechanical: it matches names in code samples. A retired name that the .NET base
  library also has is left out, so some stale samples go unreported, and a page that never names a new
  member is not flagged for missing it. Read the page's date next to the version's publish date.
- Analyzer and source-generator projects are a special case: they pin `Microsoft.CodeAnalysis` to the
  compiler inside their SDK, not to the newest version on nuget.org.

The notes quote no documentation text. Page titles, dates and links come from Microsoft Learn; the pages
themselves are licensed by Microsoft under CC BY 4.0. The scripts are [MIT licensed](LICENSE).

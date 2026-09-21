# Command Line Reference

## Navigation

| Task | macOS/Linux | Windows PowerShell | Windows Command Prompt |
| --- | --- | --- | --- |
| Show current folder | `pwd` | `pwd` or `Get-Location` | `cd` |
| List files | `ls` | `ls` or `Get-ChildItem` | `dir` |
| List hidden files | `ls -la` | `Get-ChildItem -Force` | `dir /a` |
| Move into a folder | `cd folder` | `cd folder` | `cd folder` |
| Move up one folder | `cd ..` | `cd ..` | `cd ..` |
| Go to home folder | `cd ~` | `cd ~` | `cd %USERPROFILE%` |
| Clear the screen | `clear` | `clear` or `cls` | `cls` |

## Creating and removing

| Task | macOS/Linux | Windows PowerShell | Windows Command Prompt |
| --- | --- | --- | --- |
| Create folder | `mkdir reports` | `mkdir reports` | `mkdir reports` |
| Create empty file | `touch notes.txt` | `New-Item notes.txt` | `type nul > notes.txt` |
| Copy file | `cp a.txt b.txt` | `Copy-Item a.txt b.txt` | `copy a.txt b.txt` |
| Move or rename file | `mv old.txt new.txt` | `Move-Item old.txt new.txt` | `move old.txt new.txt` |
| Remove one file | `rm notes.txt` | `Remove-Item notes.txt` | `del notes.txt` |
| Remove an empty folder | `rmdir reports` | `Remove-Item reports` | `rmdir reports` |

## Deletion warning

Deletion commands do not behave like dragging a file to the trash. In many terminals, deleted files are gone immediately.

Avoid `rm -rf` in this class:

```bash
rm -rf folder_name
rm -rf *
rm -rf .
```

Why it is dangerous:

- `rm` means remove.
- `-r` means recursive: remove folders and everything inside them.
- `-f` means force: do not ask for confirmation.

Before deleting anything, always check:

```bash
pwd
ls
```

## Inspecting files

| Task | macOS/Linux | Windows PowerShell | Windows Command Prompt |
| --- | --- | --- | --- |
| Print file contents | `cat file.txt` | `Get-Content file.txt` | `type file.txt` |
| First lines | `head file.txt` | `Get-Content file.txt -Head 10` | Not built in |
| Last lines | `tail file.txt` | `Get-Content file.txt -Tail 10` | Not built in |
| Count lines/words | `wc file.txt` | Not built in | Not built in |

## Path shortcuts

| Symbol | Meaning |
| --- | --- |
| `.` | Current folder |
| `..` | Parent folder |
| `~` | Home folder |
| `/` | Folder separator on macOS/Linux |
| `\` | Common folder separator on Windows |

PowerShell also accepts `/` in many paths, so `cd data/raw` often works on Windows too.

## Useful habits

- Run `pwd` before working with files.
- Run `ls` before typing a filename.
- Use Tab completion for folders and filenames.
- Use the up arrow to reuse previous commands.
- Avoid spaces in project folder names when possible.
- Keep files in predictable project folders.
